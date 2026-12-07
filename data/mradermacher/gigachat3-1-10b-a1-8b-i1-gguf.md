# mradermacher/GigaChat3.1-10B-A1.8B-i1-GGUF

## Resumen

GigaChat3.1-10B-A1.8B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado originalmente por el equipo de GigaChat (Sber) y publicado en el repositorio base `airparadox/GigaChat3.1-10B-A1.8B`. Esta ficha concreta corresponde a la cuantizacion GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y motores compatibles. El modelo combina 10.672 millones de parametros totales con aproximadamente 1.800 millones de parametros activos por token, lo que ofrece un equilibrio entre capacidad y coste computacional en inferencia.

La relevancia de esta publicacion radica en su enfoque multilingue (ruso e ingles declarados), su soporte para tool calling y su ventana de contexto largo, caracteristicas orientadas a casos de uso conversacionales y de agentes. La cuantizacion i1 (imatrix) de mradermacher cubre un rango amplio de precisiones, desde IQ1_S hasta Q6_K, lo que facilita el despliegue en escenarios que van desde GPUs de gama alta hasta equipos con VRAM limitada.

El repositorio acumula mas de 5.100 descargas y esta etiquetado como compatible con endpoints, lo que sugiere su uso en infraestructuras de inferencia estandarizadas. La licencia MIT del modelo base simplifica su adopcion comercial, aunque conviene verificar las condiciones del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 10.672.535.616 |
| Parametros activos | Aproximadamente 1.800 millones (segun denominacion A1.8B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones i1); pesos originales en transformers/safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 10.672 millones de parametros totales y aproximadamente 1.800 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La model card del repositorio base incluye la etiqueta `fp8`, lo que indica que los pesos originales se distribuyen en formato de 8 bits de coma flotante, y `long-context`, que apunta a una ventana de contexto extendida aunque no se especifica su longitud exacta en la informacion disponible.

El entrenamiento incluye ajuste por instrucciones (etiqueta `instruct`) y soporte explicito para tool use. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de mradermacher utiliza un fichero imatrix (0,2 GB) para generar cuantizaciones ponderadas, lo que mejora la calidad respecto a las cuantizaciones estaticas en rangos bajos de bits.

## Capacidades

- Generacion de texto conversacional con ajuste por instrucciones.
- Razonamiento multi-paso orientado a tareas de agente.
- Soporte de tool calling y function calling, segun la etiqueta `tool-use`.
- Capacidades multilingues en ruso e ingles.
- Ventana de contexto largo (etiqueta `long-context`), aunque sin cifra publicada.
- Compatibilidad con endpoints de inferencia estandarizados.
- No se documentan capacidades de vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada en ruso e ingles: el modelo puede gestionar conversaciones multi-turno con contexto extendido, adecuado para soporte tecnico y consultas de producto en ambos idiomas.
- Agentes con tool calling: integracion en pipelines donde el modelo invoca APIs externas (calendarios, bases de datos, servicios REST) gracias a su soporte explicito de function calling.
- Asistentes de codigo en produccion: con 1.800 millones de parametros activos, el coste por token es contenido, lo que permite desplegarlo en entornos de CI/CD o como copiloto interno sin infraestructura de GPU de gama alta.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q4_K_M (6,6 GB) e i1-Q4_K_S (6,2 GB) caben en GPUs de 8 GB de VRAM, lo que habilita prototipos locales en estaciones de trabajo.
- Procesamiento de documentos largos en ruso: la ventana de contexto extendida permite resumir o extraer informacion de contratos, informes o articulos sin truncar el contenido.
- Chatbots especializados en dominio: el ajuste por instrucciones y la licencia MIT permiten fine-tuning posterior y despliegue comercial en productos verticales (legal, salud, educacion) en los idiomas soportados.
- Sistemas de enrutamiento y clasificacion: el bajo numero de parametros activos lo hace adecuado para tareas de alta concurrencia donde la latencia importa, como clasificacion de tickets o enrutamiento de consultas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: i1-IQ1_S ~2,4 GB; i1-Q2_K ~4,1 GB; i1-IQ3_S ~4,8 GB; i1-Q4_K_S ~6,2 GB; i1-Q4_K_M ~6,6 GB; i1-Q5_K_M ~7,7 GB; i1-Q6_K ~8,9 GB.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q6; A100 o H100 para despliegues de alta concurrencia con precision completa o FP8.
- Cabe en GPU de consumo: si, desde 8 GB de VRAM con cuantizaciones Q4; con 12-16 GB se pueden usar Q5 y Q6 con contexto amplio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; para los pesos originales en transformers, vLLM o TGI con soporte FP8.
- Latencia y throughput: no disponibles en la informacion proporcionada; el bajo numero de parametros activos (1.800 millones) sugiere throughput elevado en relacion con el tamano total, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| GigaChat3.1-10B-A1.8B | 10,67 B | ~1,8 B | No disponible | MIT | GGUF, safetensors |
| Modelos MoE de ~10 B comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos suficientes sobre modelos alternativos de la misma categoria (MoE de ~10 B con ~2 B activos) para establecer una comparativa rigurosa con parametros, contexto y rendimiento verificables.

## Limitaciones y advertencias

- Idiomas limitados a ruso e ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en cuantizaciones de baja precision (IQ1, IQ2, Q2_K), que degradan la calidad de forma notable.
- Las cuantizaciones por debajo de Q4 pueden producir respuestas incoherentes o perdida de capacidad de tool calling; se recomienda Q4_K_M o superior para produccion.
- La longitud exacta de contexto no esta publicada; conviene validarla empiricamente antes de disenar flujos que dependan de ventanas largas.
- Aunque la licencia es MIT, deben revisarse las condiciones del modelo base `airparadox/GigaChat3.1-10B-A1.8B` y los terminos de uso de GigaChat originales para uso comercial.
- No se documentan evaluaciones de sesgo, seguridad ni robustez adversarial en la informacion disponible.
- El repositorio tiene un numero muy bajo de likes (1), lo que no implica calidad pero si menor validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/mradermacher/GigaChat3.1-10B-A1.8B-i1-GGUF
- Modelo base: https://huggingface.co/airparadox/GigaChat3.1-10B-A1.8B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/GigaChat3.1-10B-A1.8B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#GigaChat3.1-10B-A1.8B-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
