# DenRakEiw/microduck-quacktum-leap-rollers-v16-own-policy-0836

## Resumen

`microduck-quacktum-leap-rollers-v16-own-policy-0836` es una política de control para el robot educativo microduck (Pollen Robotics), especializada en desplazamiento sobre ruedas ("rollers"). Lo publica el usuario DenRakEiw como entrada para la Arena de microduck, un entorno de competición en simulación. El modelo deriva por ajuste fino (*finetune*) de `a1rb4Ck/microduck-roller-2m`, que actuó únicamente como profesor de red de marcha.

La pieza entrenada es una red neuronal pequeña con capas ocultas de 384 y 256 neuronas que recibe 61 observaciones y emite 14 acciones a 50 Hz. La observación incluye velocidad, altura, distancia y giro de rueda. El entrenamiento combina imitación de la red de marcha del modelo base y optimización con PPO en una réplica GPU de la física de la Arena, con búsqueda posterior sobre las cinco salidas oficiales.

Su relevancia es limitada pero ilustrativa: es un ejemplo de política de refuerzo de muy bajo coste computacional, exportada a ONNX y empaquetada con un manifiesto de política para el daemon robótico, y muestra cómo se organiza un pipeline completo de RL aplicado a robótica de juguete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward (capas ocultas de 384 y 256), política de control; no es un modelo de lenguaje |
| Parametros totales | No disponible (no se publica el recuento; con 61 entradas, capas 384/256 y 14 salidas es del orden de decenas de miles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; política perpetua con observación de 61 dimensiones a 50 Hz |
| Tipos de cuantizacion | No disponible; exportación en ONNX sin cuantización declarada |
| Idiomas soportados | No aplica (modelo de robótica); idiomas no disponibles |
| Licencia | No disponible en los metadatos; la model card impone una regla informal de atribución ("DenRakEiw's Unpaid Intern") si se editan o empalman sus marchas |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La política es una red densa de dos capas ocultas (384 y 256 neuronas) que consume 61 dimensiones de observación —incluyendo velocidad, altura, distancia y giro de rueda— y produce 14 acciones a 50 Hz. El normalizador de observaciones va incorporado dentro de `policy.onnx`, de modo que el robot alimenta observaciones en bruto. El fichero NO contiene la red entrenada como tal: la Arena no entrega a las entradas la velocidad, altura y distancia que la red necesita, así que el fichero reproduce cinco marchas grabadas, reconocidas por la pose de inicio. Desde cualquier otra pose de arranque toma el control una red de marcha más antigua del mismo autor, no entrenada sobre ruedas.

El entrenamiento tuvo dos fases: primero imitación de la red de marcha de `a1rb4Ck/microduck-roller-2m` (solo esa red, sin usar sus tablas grabadas); después optimización con PPO en una copia GPU de la física de la Arena, orientada a velocidad. Como referencia de ritmo (distancia sobre tiempo) se usó inicialmente la entrada anterior `quacktum-leap-rollers-v1-0883` —un remix de marchas públicas de jrubiosainz, rumezhak, GinDuck y alinalabaz— y más tarde `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8`; en ambos casos sin reutilizar acciones grabadas. Tras el entrenamiento se aplicó una búsqueda propia para acelerar las cinco marchas oficiales. El repositorio de entrenamiento es `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. El autor declara que el código se escribió con agentes de IA.

## Capacidades

- Control locomotriz sobre ruedas: política perpetua que ejecuta una marcha hasta recibir orden de parada.
- Reconocimiento de cinco poses de inicio oficiales de la Arena y reproducción de las marchas grabadas correspondientes.
- Fallback a una red de marcha antigua (no entrenada sobre ruedas) ante cualquier otra pose de inicio.
- Entrada de observaciones en bruto: el normalizador está integrado en el ONNX.
- Integración con el daemon robótico mediante `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-rollers-v16-own-policy-0836`.
- Sin capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Competición en la Arena de microduck: entrada lista para cargar en un slot de política y competir en las cinco salidas oficiales con una marcha afinada por búsqueda.
- Referencia docente de RL aplicado a robótica: sirve para explicar un pipeline completo de imitación + PPO + exportación ONNX en un caso de bajo coste.
- Base para entrenar políticas propias: el autor permite explícitamente usarla como profesor sin condiciones y reetiquetar el resultado.
- Estudio de transferencia de políticas entre modelos base: permite comparar el comportamiento de una política ajustada frente a `a1rb4Ck/microduck-roller-2m`.
- Validación de la integración de manifiestos: el `manifest.json` (esquema 2) es útil para probar el cargador de políticas del daemon.
- Remezcla de marchas grabadas: editar o empalmar las cinco marchas con herramientas propias para obtener variantes de velocidad (con la regla de nombre indicada por el autor).
- Análisis de políticas de muy baja latencia: permite medir el coste de inferencia de una red de decenas de miles de parámetros a 50 Hz en hardware embebido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es el tiempo de 0,836 s asociado a la entrada (leap Rolls v16) en las marchas de la Arena, sin tabla comparativa ni métricas por salida.

## Requisitos de hardware

- VRAM estimada: no disponible; una red de decenas de miles de parámetros en ONNX ocupa del orden de kilobytes, por lo que cabe en CPU y en microcontroladores.
- GPU recomendadas: no aplica; no requiere GPU para inferencia.
- Cabe en GPU de consumo: sí, con enorme margen; también en hardware embebido del microduck.
- Opciones de despliegue: `policy.onnx` mediante el runtime de microduck (librería `microduck`) y carga con `robotctl policy load`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no son aplicables).
- Latencia y throughput: frecuencia de control de 50 Hz (20 ms por ciclo); latencia real no disponible. El tiempo de 0,836 s corresponde a la marca de la marcha en la Arena, no a una medida de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `DenRakEiw/microduck-quacktum-leap-rollers-v16-own-policy-0836` | Política RL + marchas grabadas en ONNX | No disponible (red 384/256) | 61-D, 14 acciones, 50 Hz | 0,836 s en la Arena | No disponible (regla informal de nombre) | Hugging Face |
| `a1rb4Ck/microduck-roller-2m` | Política de rodillos (profesor) | No disponible | 61-D, 14 acciones, 50 Hz | No disponible | No disponible | Hugging Face |
| `DenRakEiw/quacktum-leap-rollers-v1-0883` | Entrada anterior (remix) | No disponible | 61-D, 14 acciones, 50 Hz | 0,883 s | No disponible | Hugging Face |
| `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8` | Política de rodillos propia | No disponible | 61-D, 14 acciones, 50 Hz | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo para simulación: la model card indica explícitamente "simulation only, not for a real robot".
- El fichero no contiene la red entrenada; reproduce cinco marchas grabadas reconocidas por la pose de inicio. Fuera de esas poses actúa una red antigua que no fue entrenada sobre ruedas, con comportamiento previsiblemente peor.
- La red necesita velocidad, altura y distancia, datos que la Arena no proporciona a las entradas: esa es la razón técnica de que solo haya marchas grabadas.
- Dependencia de la física de la Arena: la política se optimizó en una copia de dicha física; no hay datos sobre robustez ante perturbaciones, cambios de superficie o carga.
- Entrenamiento exportado desde un checkout con cambios sin confirmar, lo que dificulta la reproducibilidad exacta.
- Licencia no disponible en los metadatos; el autor fija por su cuenta una regla de atribución nominal para derivados que editen o empalmen sus marchas, sin efecto jurídico claro.
- Sin datos de generalización fuera de las cinco salidas oficiales ni de estabilidad a largo plazo en marcha perpetua.
- Sin idiomas, visión ni lenguaje: no es un modelo de propósito general y no debe evaluarse con benchmarks de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v16-own-policy-0836
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Referencia previa citada: `DenRakEiw/quacktum-leap-rollers-v1-0883`
- Referencia de ritmo citada: `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8`
- Documentación del manifiesto: `docs/policy-manifest.md` en el repositorio del daemon
