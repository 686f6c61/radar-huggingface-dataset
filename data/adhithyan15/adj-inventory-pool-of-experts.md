# adhithyan15/adj-inventory-pool-of-experts

## Resumen

adj-inventory-pool-of-experts es un artefacto de inferencia offline publicado por adhithyan15 en Hugging Face, orientado a la extraccion de hechos de inventario a partir de notas sinteticas en ingles. No es un modelo generativo generalista: combina un router CNN a nivel de byte que selecciona cero, uno o dos especialistas, y unos especialistas que extraen hechos de ubicacion y estado junto con sus intervalos de bytes en la entrada original. Una regla determinista posterior une los hechos del mismo articulo para derivar el predicado `hold_in_bay`.

El paquete completo de pesos ocupa 223.376 bytes y contiene 53.702 parametros aprendidos, repartidos en tres ficheros NumPy (`router.npz`, `location.npz`, `status.npz`). La inferencia se ejecuta solo con NumPy, sin GPU, sin framework de deep learning y sin salida a red, lo que lo hace adecuado para despliegues locales y auditables en CPU.

Su relevancia actual no reside en la escala, sino en el diseno: router con politica de residencia de especialistas y traza de eventos de cache, decodificacion restringida y salida JSON determinista con spans de bytes verificables. Ademas, el bundle puede exportarse a un programa ADJ que se ejecuta en un interprete nativo para reproducir las conclusiones y sus pruebas sin cargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | router CNN a nivel de byte con pool de especialistas (seleccion de 0, 1 o 2) y paso de regla determinista |
| Parametros totales | 53.702 parametros aprendidos (223.376 bytes en los tres ficheros de pesos exportados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos exportados como arrays NumPy en `.npz`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `.npz` (arrays NumPy); artefacto complementario `.adj` para replay en el interprete ADJ |
| Libreria | custom |
| Tamano del repositorio | 0.0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El sistema combina dos piezas. Primero, un router CNN a nivel de byte, entrenado, decide que especialistas se cargan en memoria para cada peticion: ninguno, uno o dos. Segundo, los especialistas de ubicacion y estado extraen hechos estructurados (`location` con `item_id` y `bay`; `status` con `item_id` y `status` con valores `held` o `released`) y devuelven, para cada campo, un par `[start, end]` de posiciones de byte UTF-8 en la entrada exacta.

Sobre esos hechos se aplica una regla determinista que deriva `hold_in_bay`: si un articulo tiene ubicacion y estado `held`, se concluye que esta retenido en esa bahia. El paquete incluye decodificacion restringida, una cache LRU de especialistas con eventos `load`, `hit`, `evict` y `reload`, y una CLI (`infer.py`) con los comandos `demo` y `predict`. La politica de enrutado puede ser `learned` (por defecto) o `always-both`, y el limite de residencia controla cuantos especialistas se mantienen cargados a la vez.

Los datos de entrenamiento proceden del dataset `adhithyan15/adj-inventory-pool-of-experts` y las etiquetas del autor lo describen como datos sinteticos. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO; tampoco se describen innovaciones de decodificacion especulativa o atencion lineal. El bundle incluye `metrics.json` con la salida de la ultima ejecucion de entrenamiento, pero no se publican sus valores en la model card.

El flujo admite ademas una exportacion a ADJ: cada caso genera un `case.adj` con relaciones citadas, la regla `hold_in_bay` y una consulta, de modo que el programa puede reproducirse en un interprete nativo (Rust) leyendo unicamente el programa, sin router ni especialistas.

## Capacidades

- Extraccion de hechos de ubicacion: identifica el articulo y la bahia destino en notas en ingles.
- Extraccion de hechos de estado: identifica articulo y estado, restringido a `held` o `released`.
- Trazabilidad por span: devuelve intervalos `[start, end]` en bytes UTF-8 sobre la entrada original para cada campo extraido.
- Decodificacion restringida a firmas y etiquetas validas del contrato.
- Enrutado aprendido con seleccion de cero, uno o dos especialistas por peticion.
- Gestion de residencia de especialistas con cache LRU y traza de eventos (`load`, `hit`, `evict`, `reload`).
- Regla determinista que deriva `hold_in_bay` cuando ubicacion y estado `held` coinciden en el mismo articulo.
- Salida JSON determinista para un bundle, entrada, politica y limite de residencia fijos.
- Exportacion y replay en ADJ con pasos de prueba y localizadores de premisas.
- Ejecucion local en CPU con NumPy y salida sin dependencia de red.

## Casos de uso

- Validacion de notas de almacen en un pipeline ETL: el modelo transforma texto libre de inventario en hechos estructurados con spans verificables, lo que permite auditar cada campo contra el fichero original antes de escribir en base de datos.
- Generacion de alertas de retencion en bahia: la regla `hold_in_bay` produce una conclusion explicita cuando un articulo retenido tiene ubicacion asignada, y las pruebas citadas permiten mostrar al operario exactamente que frases la sustentan.
- Ejecucion en entornos sin GPU ni red: al requerir solo NumPy y pesar 223.376 bytes, puede embeberse en dispositivos o contenedores restringidos que no admiten pesos grandes ni llamadas a servicios externos.
- Replay forense de decisiones: el `case.adj` generado permite reproducir la conclusion y sus premisas con el interprete ADJ sin cargar el router ni los especialistas, util para auditoria posterior.
- Prototipado de enrutado de especialistas: la CLI permite comparar `--policy learned` con `--policy always-both` y distintos limites de residencia, y los eventos de cache permiten medir el coste de cargar y desalojar especialistas.
- Pruebas de regresion de sistemas de extraccion: al ser la salida determinista para una entrada fija, sirve como caso de prueba estable en integracion continua para verificar cambios en el contrato JSON (`adj-inventory/1`).
- Demo reproducible de razonamiento con pruebas: `demo` genera reportes con rutas seleccionadas, eventos de cache, hechos extraidos y respuestas de recuerdo en ADJ con pasos de prueba, para ilustrar sistemas neuro-simbolicos de pequena escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El bundle incluye `metrics.json`, descrito como la salida de la ultima ejecucion de entrenamiento, pero sus cifras no aparecen en la model card ni en los metadatos consultados.

## Requisitos de hardware

- Inferencia en CPU con NumPy como unica dependencia de ejecucion; no requiere GPU.
- Huella de pesos muy reducida: 223.376 bytes y 53.702 parametros, por lo que cabe en cualquier equipo con Python y NumPy.
- Recomendaciones de GPU: no proceden; el diseno es CPU-only y se etiqueta explicitamente con `cpu`.
- Opciones de despliegue: ejecucion directa con `python infer.py predict ...` o `python infer.py demo --limits 1 2`, y replay con `adj_demo.py` contra el CLI nativo ADJ (requiere Git y Cargo para compilar el interprete con `install_adj.py`).
- vLLM, llama.cpp, Ollama y TGI no son aplicables a este formato de artefacto (`.npz` y libreria `custom`).
- Latencia y throughput: no disponibles. La model card solo indica que la salida es determinista y que la politica de residencia (`--limits`) controla cuantos especialistas permanecen cargados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adj-inventory-pool-of-experts | 53.702 aprendidos (223.376 bytes) | no disponible | extraccion de hechos de inventario con spans y regla determinista | MIT | Hugging Face, bundle offline en NumPy |
| Alternativas generalistas tipo SLM (p. ej. familias Qwen/SmolLM en modelos de licencia abierta) | no disponible para comparacion directa | no disponible | generacion y extraccion generica de texto | variable segun modelo | repositorios publicos con GGUF y safetensors |
| Sistemas de extraccion clasicos (reglas o NER supervisado) | no disponible | no disponible | extraccion de entidades y relaciones | variable | librerias de NLP |

No se dispone de datos de benchmarks para situar este modelo frente a alternativas concretas de la misma categoria, por lo que cualquier comparacion cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Dominio muy restringido: las etiquetas del repositorio indican datos sinteticos y notas de inventario en ingles; no hay evidencia de generalizacion a texto real, otros dominios u otros esquemas de hechos.
- Unico idioma declarado: ingles (`en`). No se indica soporte multilingue.
- La ventana de contexto no esta documentada; la decodificacion restringida y el contrato JSON limitan la salida a las firmas previstas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el diseno de spans y regla determinista reduce, pero no elimina por si solo, extracciones incorrectas.
- Sesgos conocidos: no disponibles. Al entrenar sobre datos sinteticos, la distribucion de notas puede diferir de la real.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, con atribucion y conservacion del aviso de copyright; conviene revisar tambien la licencia del interprete ADJ externo que se compila para el replay.
- Requiere el directorio raiz del repositorio como origen del bundle: los codigos `item_id` y `bay` se resuelven por contiguidad en los bytes de la entrada, por lo que entradas con codificaciones distintas de UTF-8 pueden producir spans inesperados.
- Repositorio con 0 descargas y 0 likes y actualizado el mismo dia de su creacion: no hay senales de adopcion ni de mantenimiento a largo plazo.
- El replay en ADJ depende de una version fijada (pin) del CLI nativo en GitHub, lo que anade una dependencia de compilacion con Git y Cargo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adhithyan15/adj-inventory-pool-of-experts
- Dataset referenciado: https://huggingface.co/datasets/adhithyan15/adj-inventory-pool-of-experts
- Codigo fuente del CLI ADJ fijado: https://github.com/adhithyan15/coding-adventures/tree/153ddb14f32e057d6f71bb45a67d33c54ace94c4/code/packages/rust/adj-lang-cli
