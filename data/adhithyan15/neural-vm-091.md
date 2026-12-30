# adhithyan15/neural-vm-091

## Resumen

`adhithyan15/neural-vm-091` es un artefacto de demostración técnica publicado por el usuario adhithyan15 dentro de la suite de pruebas de estrés Neural Graph VM del proyecto `coding-adventures`. No es un modelo de lenguaje: se trata de un regresor afín de una entrada y una salida (dos coeficientes numéricos) entrenado para aproximar una función sintética conocida, `y = -0.125 * x - 0.875`, y empaquetado en SafeTensors. Su relevancia es de tipo metodológico: documenta un flujo numérico de grafos, cursor de muestras y checkpoints determinista para un motor de VM numérica, no capacidades de razonamiento en lenguaje natural.

La ficha describe un componente de 2 parámetros numéricos F64 sin arquitectura transformer, sin tokenizador, sin ventana de contexto y sin idiomas. Los datos de la model card reflejan una evaluación numérica mínima (MAE de 1,11e-16 sobre 4 entradas de validación frente a 0,125 de la línea base) y el propio autor indica que el rendimiento de despliegue y la transferencia a observaciones reales no han sido medidos.

A efectos prácticos, debe considerarse un ejemplo reproducible de entrenamiento SGD escalar (200 actualizaciones, learning rate 0,08) y de serialización de estado, no un modelo utilizable en tareas de IA generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor afín escalar (dos coeficientes: peso y sesgo); no es transformer, MoE, SSM ni híbrida. Etiquetado como Neural VM affine model |
| Parametros totales | 2 coeficientes numéricos F64 (el recuento de parámetros del repo está sin verificar y no se infiere tamaño a partir de él) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; no existe ventana de contexto, acepta hasta 64 entradas escalares finitas por inferencia |
| Tipos de cuantizacion | No disponible; los pesos se serializan en F64 SafeTensors |
| Idiomas soportados | No disponibles; no procesa lenguaje |
| Licencia | MIT |
| Formato de pesos | SafeTensors (F64); el ejemplo de carga usa aritmética escalar directa en Python 3.12 |

## Arquitectura y entrenamiento

El modelo implementa una función afín `ŷ = w * x + b`. La ecuación generadora es `y = -0.125 * x - 0.875` y la ecuación aprendida es `ŷ = -0.12500000000000006 * x - 0.8749999999999999`, lo que confirma una recuperación de coeficientes con error en el orden de 1e-16 en doble precisión. Los pesos ocupan un repositorio de 0,0 GB y contienen únicamente dos números.

El entrenamiento se ejecutó en Python 3.12 a través de las interfaces públicas de Neural VM: compilación del grafo escalar, creación de estado de parámetros y optimizador, y envío de las filas de entrenamiento del dataset sintético en su orden exacto con un ID de secuencia fijo y un cursor de muestras base cero. Cada paso evaluó la predicción previa a la actualización y el error cuadrático, acumuló gradientes y aplicó una actualización SGD. Se realizaron 200 actualizaciones con learning rate 0,08. El autor verificó la reproducibilidad restaurando el checkpoint del paso 112 y reproduciendo el estado final serializado, y comprobó que la salida forward de la VM congelada coincide con el cálculo escalar en menos de 1e-12 de error absoluto. No hubo RLHF, DPO ni datos de texto: el dataset es sintético y las filas de entrenamiento y validación están publicadas en un dataset emparejado.

## Capacidades

- Regresión numérica escalar de una entrada y una salida: acepta valores `x` finitos y devuelve una estimación escalar finita `ŷ`.
- Ejecución de hasta 64 entradas escalares finitas por llamada mediante el script `predict.py`, que devuelve el ID del modelo y predicciones JSON para `y = weight * x + bias`.
- Verificación de paridad numérica: el forward de la VM congelada coincide con aritmética escalar en 1e-12 de error absoluto.
- Reproducibilidad de entrenamiento y checkpoints: permite restaurar un estado intermedio (paso 112) y replicar el estado final.
- No incluye generación de texto, razonamiento, código, matemáticas simbólicas, visión, audio, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento ni de decodificación especulativa.

## Casos de uso

- Pruebas de regresión numérica sintética: sirve como caso de referencia con solución analítica conocida para validar que un motor de entrenamiento recupera coeficientes de una función afín dentro de tolerancias de doble precisión.
- Verificación de contratos de checkpoint: el flujo de restaurar el paso 112 y reproducir el estado final permite comprobar que una implementación de la VM maneja correctamente el ID de secuencia, el cursor de muestras y la serialización.
- Validación de paridad entre backends numéricos: la comparación entre la salida forward de la VM y la aritmética escalar directa (menos de 1e-12) sirve para detectar derivas en wrappers de distintos lenguajes.
- Pruebas de humo en pipelines de SafeTensors F64: el repositorio permite comprobar que un cargador lee correctamente tensores de doble precisión con dos coeficientes y devuelve predicciones en JSON.
- Evaluación de líneas base estadísticas: el MAE de validación (1,11e-16) frente a la línea base de la media de entrenamiento (0,125) ofrece una referencia cuantitativa para comparar metodologías de ajuste.
- Integración en suites de estrés de VM de grafos: se puede emplear como caso mínimo reproducible en pruebas de integración continua que verifiquen estabilidad numérica y determinismo del optimizador SGD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos reportados son de validación sintética:

| Metrica | Valor |
|---|---|
| MAE en validación (4 entradas sintéticas) | 1,11022302e-16 |
| MAE de la línea base (media de entrenamiento) | 0,125 |
| Error absoluto del forward de la VM congelada frente al cálculo escalar | Menor que 1e-12 |
| Actualizaciones de entrenamiento | 200 (SGD, learning rate 0,08) |

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; los pesos son dos coeficientes F64. No se han publicado mediciones de VRAM y el autor advierte que no se infiera tamaño de pesos ni VRAM a partir del recuento de parámetros del repositorio.
- GPU recomendadas: no disponible; el cómputo es aritmética escalar y se ejecuta en CPU.
- Cabe en cualquier GPU de consumo y también en CPU: el ejemplo de carga y predicción se ejecuta con Python 3.12 y `predict.py` sin dependencias de aceleración.
- Opciones de despliegue: el autor documenta un script Python (`requirements.txt` + `predict.py -1.5 0.5 1.5`) con carga de SafeTensors F64 y aritmética escalar. No se ha probado la integración con Transformers. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han medido.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (regresores afín escalares empaquetados en SafeTensors dentro de una VM de grafos numérica).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adhithyan15/neural-vm-091 | 2 coeficientes F64 | No aplica (hasta 64 entradas escalares) | MAE 1,11e-16 en validación sintética | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El propio autor indica que el rendimiento de despliegue y la transferencia a observaciones reales no se han medido; las métricas provienen de 4 entradas sintéticas de validación.
- El modelo solo aproxima la función afín `y = -0.125 * x - 0.875`; fuera de ese dominio sintético no tiene capacidad predictiva documentada.
- No es un modelo de lenguaje: no tiene tokenizador, no procesa texto, no soporta idiomas y no dispone de ventana de contexto.
- El alcance del recuento de parámetros del repositorio está sin verificar; no debe usarse para inferir tamaño de pesos ni VRAM.
- La integración con Transformers está sin probar; el único flujo validado es el script Python con aritmética escalar directa.
- Solo se ejercitó Python 3.12; otros wrappers de lenguaje quedan fuera de la evaluación y requerirían una API de grafo, entrenamiento y estado equivalente que preserve el contrato numérico, de cursor de muestras y de checkpoints.
- Licencia MIT: permite uso comercial y modificación con atribución; debe consultarse el fichero `LICENSE` para los términos exactos.
- No se han publicado sesgos conocidos, tasas de alucinación ni datos en tiempo de ejecución, al no tratarse de un modelo generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/neural-vm-091
- Dataset emparejado (revisión 2e9aac3690921d3c34add8efd36f86535bdd2ebf): https://huggingface.co/datasets/adhithyan15/neural-vm-091/tree/2e9aac3690921d3c34add8efd36f86535bdd2ebf
- Repositorio fuente, coding-adventures (commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
