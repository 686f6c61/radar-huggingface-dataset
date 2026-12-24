# ceyylmz/se-primer-uyum

## Resumen

SE Primer uyum modeli v1.0 es un clasificador tabular muy pequeno desarrollado por el usuario de Hugging Face `ceyylmz`. Su funcion concreta es estimar, dentro del juego educativo "SE Primer", la probabilidad de que el jugador elija la opcion arriesgada en la siguiente decision. Si la probabilidad supera el umbral de 0,36, el juego activa una ayuda contextual (tarjeta de pregunta, 20 segundos adicionales y explicacion sencilla).

Tecnicamente no es un modelo de lenguaje: es un pipeline de estandarizacion seguido de una regresion logistica de scikit-learn exportada a ONNX. Toma siete caracteristicas numericas de la sesion del jugador (nivel declarado, numero de escena, repeticiones, tiempo del paso anterior, cambios de opcion, decisiones arriesgadas previas y mensajes al tutor) y devuelve una probabilidad binaria en la columna `probabilities`.

Su relevancia es limitada y muy acotada: se trata de un prototipo educativo entrenado exclusivamente con 400 sesiones sinteticas (1.200 decisiones) generadas mediante un script con semilla 42, sin ningun dato real de usuarios. La model card reconoce explicitamente que las metricas solo miden la capacidad de recuperar la regla sintetica asumida por el autor y no el rendimiento con jugadores reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estandarizacion + regresion logistica (scikit-learn), exportada a ONNX |
| Parametros totales | 7 coeficientes de entrada mas termino independiente (modelo lineal; recuento exacto no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion tabular sobre un vector de 7 caracteristicas por decision) |
| Tipos de cuantizacion | no disponible (modelo lineal en ONNX, sin cuantizacion publicada) |
| Idiomas soportados | Turco (`tr`) en la documentacion y el juego; las caracteristicas son numericas |
| Licencia | no disponible |
| Formato de pesos | ONNX (`model.onnx`) mas `config.json` con el contrato de entrada |

Caracteristicas de entrada, en orden: `seviye` (0-1), `sahne_no` (1-3), `tekrar_no` (0-5), `onceki_sure_sn` (0-120), `gidip_gelme` (0-10), `onceki_riskli_sayisi` (0-2) e `ipucu_sayisi` (0-5). Los valores se recortan al rango antes de la inferencia.

## Arquitectura y entrenamiento

El pipeline consiste en un `StandardScaler` seguido de `LogisticRegression` de scikit-learn, convertido a un grafo ONNX. La salida tiene dos columnas en `probabilities`; la segunda corresponde a la probabilidad de elegir la opcion arriesgada. El umbral de activacion de la ayuda es 0,36, fijado en la definicion del producto.

El entrenamiento se realizo sobre 400 sesiones sinteticas con 3 decisiones cada una, generadas por el script `sentetik.py` con semilla 42. La regla generadora es una suposicion del propio autor, no un comportamiento observado. No se emplearon sesiones reales ni datos personales. No se documenta ningun proceso de ajuste fino, RLHF, DPO ni validacion cruzada mas alla de la division de test descrita.

## Capacidades

- Clasificacion tabular binaria: estima la probabilidad de que el jugador elija la opcion arriesgada en una decision concreta.
- Inferencia con un vector fijo de 7 caracteristicas numericas, con recorte previo al rango definido.
- Exportacion a ONNX para ejecucion portable sin dependencia de scikit-learn en produccion.
- Contrato de entrada documentado en `config.json`, lo que facilita la integracion en el motor del juego.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.
- No tiene capacidades multilingues mas alla de las etiquetas en turco del juego.

## Casos de uso

- Activacion de ayudas adaptativas en el juego: el motor envia el vector de la sesion antes de mostrar una decision y, si la probabilidad supera 0,36, despliega la tarjeta de pregunta, los 20 segundos extra y la explicacion sencilla. El modelo es adecuado porque la inferencia es trivial en coste y el umbral esta calibrado hacia la sobreactivacion.
- Prototipado rapido de logica de andamiaje educativo: sirve como referencia funcional para disenar reglas de apoyo antes de disponer de datos reales de jugadores.
- Ejemplo docente de pipeline completo con scikit-learn y ONNX: permite mostrar estandarizacion, entrenamiento lineal, exportacion y contrato de entrada en un caso con datos tabulares sencillos.
- Evaluacion comparativa frente a reglas heuristicas: la model card incluye la precision de la regla v1 (0,41) como linea base frente a la precision del modelo (0,53), lo que permite discutir cuando un modelo aporta valor sobre una regla escrita a mano.
- Pruebas de integracion del motor del juego en CI: al ser un grafo ONNX pequeno y determinista, puede usarse para validar el contrato de entrada y el comportamiento del umbral en pruebas automatizadas.
- Investigacion sobre sesgos de telemetria: el propio modelo documenta que `gidip_gelme` se mide con raton y teclado y vale casi siempre 0 en pantalla tactil, lo que lo convierte en un caso practico para estudiar como la instrumentacion incompleta degrada un clasificador.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Conjunto | Decisiones | ROC AUC | Sensibilidad | Precision | Precision de la regla v1 | Tasa de activacion de la ayuda |
|---|---:|---:|---:|---:|---:|---:|
| Division de test | 300 | 0,78 | 0,79 | 0,53 | 0,41 | 0,51 |

Umbrales de aceptacion fijados antes del entrenamiento: ROC AUC minimo 0,70, sensibilidad minima 0,65 y precision superior a la de la regla v1. El autor no publica comparaciones con otros modelos. Las cifras miden unicamente la recuperacion de la regla sintetica definida por el autor.

## Requisitos de hardware

- VRAM estimada: practicamente nula. Es un modelo lineal con 7 entradas; el grafo ONNX ocupa del orden de kilobytes (el repositorio figura con 0,0 GB).
- GPU recomendadas: no necesita GPU. Cualquier CPU moderna ejecuta la inferencia en microsegundos.
- Cabe en cualquier GPU de consumo y tambien en telefonos, navegadores (ONNX Runtime Web) o microcontroladores con soporte ONNX.
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript, movil), scikit-learn en servidor, o conversion adicional a otros formatos si el motor del juego lo requiere.
- Latencia y throughput: no disponible en la informacion proporcionada; por la naturaleza del modelo se espera una latencia despreciable frente al resto del bucle del juego.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Metricas publicadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ceyylmz/se-primer-uyum` | Estandarizacion + regresion logistica (ONNX) | 7 caracteristicas tabulares | ROC AUC 0,78, sensibilidad 0,79, precision 0,53 en 300 decisiones sinteticas | no disponible | Hugging Face |
| Regla v1 del propio juego | Heuristica manual | mismas caracteristicas | Precision 0,41 | no aplica | Interna del proyecto |
| Clasificador tabular con gradient boosting | Arboles (p. ej. LightGBM/XGBoost) | 7 caracteristicas tabulares | no disponible en esta ficha | no disponible | Bibliotecas de uso comun |
| Modelo de lenguaje de proposito general | Transformer | Texto | no comparable | segun modelo | Amplia |

No se dispone de resultados de benchmarks del modelo frente a alternativas en la informacion proporcionada. Para un problema de 7 caracteristicas y 1.200 ejemplos sinteticos, las alternativas tipicas son heuristicas escritas a mano o clasificadores tabulares sencillos; no existe comparativa publicada.

## Limitaciones y advertencias

- Cero sesiones reales: todas las metricas provienen de 400 sesiones sinteticas con la regla asumida por el autor. Un ROC AUC alto no implica buen rendimiento con jugadores reales.
- La precision de 0,53 sobre 300 decisiones sinteticas indica que cerca de la mitad de las activaciones de ayuda corresponden a jugadores que iban a elegir la opcion segura; alrededor de 47 de cada 100 ayudas se abren innecesariamente, algo aceptado deliberadamente porque la ayuda es inocua.
- `gidip_gelme` se mide con raton y teclado y vale casi siempre 0 en pantalla tactil, por lo que la indecision de los jugadores en movil se captura de forma deficiente.
- Entrenado con un unico escenario y tres decisiones; no es transferible a otros escenarios sin reentrenamiento.
- Licencia no declarada: no hay permiso explicito para uso comercial ni para redistribucion, lo que bloquea su adopcion en produccion sin aclaracion legal.
- Riesgo de sobreajuste al generador sintetico: el modelo puede estar reproduciendo el sesgo de la regla escrita por el autor en lugar de un patron conductual genuino.
- La model card prohibe explicitamente su uso para calificar o clasificar a estudiantes, para sacar conclusiones sobre conocimiento, atencion o personalidad, y para decisiones de gestion de emergencias o salud.
- Las etiquetas y la documentacion estan en turco; el resto de la ficha del modelo no ofrece metadatos en otros idiomas.
- No depende de texto generado, por lo que no hay riesgo de alucinacion en sentido estricto, pero si riesgo de predicciones mal calibradas fuera de la distribucion de rangos documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ceyylmz/se-primer-uyum
- Script de generacion de datos sinteticos (`sentetik.py`): no disponible como enlace publico en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
