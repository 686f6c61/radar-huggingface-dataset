# missiekahsay/gpt-oss-20b-testwriter-sft

## Resumen

gpt-oss-20b-testwriter-sft es un ajuste fino supervisado (SFT) del modelo abierto gpt-oss-20b de OpenAI, desarrollado por el usuario missiekahsay para la competicion White Circle Halo (pista ft-gpt-oss). El modelo parte de los pesos BF16 publicados por Unsloth (unsloth/gpt-oss-20b-BF16) y se ha especializado mediante LoRA en la generacion de tests unitarios, un caso de uso concreto dentro de la ingenieria de software.

El entrenamiento consistio en un LoRA SFT con rango 64 y alpha 128, durante 2 epocas con semilla 42, ejecutado en una unica GPU B200. El dataset de entrenamiento (missiekahsay/testwriter-train) se construyo a partir de las propias respuestas de escritura de tests del modelo que obtuvieron una puntuacion de 1.0, es decir, un proceso de auto-destilacion filtrado por calidad. Los pesos resultantes se fusionaron en un checkpoint BF16.

Con 20.914.757.184 parametros (aproximadamente 20,9 mil millones), este modelo hereda la arquitectura y las capacidades del gpt-oss-20b original, pero orienta su comportamiento hacia la generacion de pruebas automatizadas. Es relevante para equipos que quieran evaluar tecnicas de SFT sobre modelos abiertos con licencia Apache-2.0 y para quienes necesiten un generador de tests especializado desplegable en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de gpt-oss-20b; detalles de atencion y capas no disponibles en la informacion proporcionada) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es BF16; el modelo base admite cuantizaciones derivadas de gpt-oss-20b, no confirmadas aqui) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del gpt-oss-20b de OpenAI, un transformer decoder-only de aproximadamente 20,9 mil millones de parametros. La informacion proporcionada no detalla la configuracion interna de capas, cabezas de atencion ni mecanismos especificos (por ejemplo, si emplea atencion lineal o decodificacion especulativa), por lo que esos datos se consideran no disponibles. El checkpoint publicado corresponde a los pesos BF16 fusionados tras el entrenamiento LoRA.

El proceso de entrenamiento fue un SFT con LoRA de rango 64 y alpha 128, dos epocas, semilla 42 y una sola GPU B200, gestionado con la herramienta Halo 1.3.0. El dataset (missiekahsay/testwriter-train) se genero a partir de las respuestas del propio modelo a tareas de escritura de tests que alcanzaron una puntuacion de 1.0, lo que constituye una forma de auto-destilacion con filtrado por recompensa. Este modelo es la etapa 1 de un pipeline mayor (gpt-oss-20b-testwriter); los grupos de la etapa 2 (GRPO) se muestrearon a partir de este checkpoint, lo que indica que el SFT sirvio como modelo de referencia para un refinamiento posterior con aprendizaje por refuerzo.

## Capacidades

- Generacion de texto conversacional y finalizacion de instrucciones, heredadas del modelo base.
- Generacion de tests unitarios, capacidad objetivo del ajuste fino.
- Razonamiento multi-paso y soporte de tool calling: presumiblemente heredados de gpt-oss-20b, aunque no se documentan explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no confirmado para este ajuste, aunque el modelo base gpt-oss-20b lo incorpora.

## Casos de uso

- Generacion de tests unitarios en pipelines de CI: el modelo puede producir suites de pruebas a partir de descripciones de funciones o fragmentos de codigo, reduciendo el trabajo manual en equipos de desarrollo.
- Aumento de cobertura en proyectos legacy: dado un modulo sin tests, el modelo puede proponer casos de prueba que cubran caminos principales y de error.
- Revision de codigo asistida: integrado en un bot de revision de pull requests, puede sugerir tests faltantes para los cambios detectados.
- Formacion y docencia: util como ejemplo practico de SFT sobre modelos abiertos y de construccion de datasets por auto-destilacion filtrada.
- Investigacion en ajuste fino: sirve como punto de partida o referencia para experimentos de LoRA SFT y GRPO sobre gpt-oss-20b.
- Despliegue on-premise: al tener licencia Apache-2.0 y pesos abiertos, puede ejecutarse en infraestructura propia para entornos con requisitos de privacidad.
- Evaluacion comparativa de tecnicas de entrenamiento: permite medir el impacto de un SFT especializado frente al modelo base en tareas de generacion de tests.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 de ~20,9 mil millones de parametros requiere aproximadamente 42 GB solo para los pesos, mas memoria para activaciones y cache KV; en la practica se necesitan 48-80 GB para inferencia comoda en BF16.
- Cuantizaciones de 8 bits o 4 bits reducen el requisito a rangos aproximados de 21 GB y 11-13 GB respectivamente, aunque no se confirman formatos GGUF publicados para este ajuste.
- GPU recomendadas: B200 (usada en entrenamiento), A100 80 GB, H100 80 GB para BF16; RTX 4090 (24 GB) solo viable con cuantizacion agresiva.
- Cabe en GPU de consumo: posible en RTX 4090 o similares unicamente con cuantizacion de 4 bits, sujeto a disponibilidad de pesos cuantizados.
- Opciones de despliegue: transformers (libreria declarada), y potencialmente vLLM, TGI o llama.cpp si se generan los formatos correspondientes; no confirmado en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| gpt-oss-20b-testwriter-sft | ~20,9 B | no disponible | Apache-2.0 | Tests unitarios (SFT) |
| openai/gpt-oss-20b | ~20,9 B | no disponible | Apache-2.0 | Proposito general |
| unsloth/gpt-oss-20b-BF16 | ~20,9 B | no disponible | Apache-2.0 | Proposito general (pesos BF16) |
| missiekahsay/gpt-oss-20b-testwriter | no disponible | no disponible | Apache-2.0 | Tests unitarios (SFT + GRPO) |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento que permitan contrastarlo con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste se ha realizado sobre respuestas de escritura de tests, lo que puede degradar capacidades generales respecto al modelo base.
- Riesgo de alucinacion: como todo modelo generativo, puede producir tests sintacticamente validos pero semanticamente incorrectos o que no compilan.
- Sesgos: no documentados en la informacion disponible; hereda los del modelo base gpt-oss-20b.
- Idiomas: no se especifican los idiomas soportados; el dataset de entrenamiento parece orientado al ingles tecnico.
- Contexto: la longitud de contexto no esta documentada para este ajuste.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento.
- Madurez: con 33 descargas y 0 likes, es un modelo experimental de competicion, sin validacion externa ni benchmarks publicados.
- Fecha de creacion: el repositorio indica 2026-12-04, dato que conviene contrastar antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/missiekahsay/gpt-oss-20b-testwriter-sft
- Modelo de etapa 2: https://huggingface.co/missiekahsay/gpt-oss-20b-testwriter
- Dataset de entrenamiento: https://huggingface.co/datasets/missiekahsay/testwriter-train
- Modelo base (Unsloth): https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Codigo (rama work, carpeta testwriter): https://github.com/MissieKahsay/halo/tree/work/testwriter
- Writeup en Spaces: https://huggingface.co/spaces/missiekahsay/testwriter
