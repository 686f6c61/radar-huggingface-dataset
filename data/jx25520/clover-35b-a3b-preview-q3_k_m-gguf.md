# jx25520/clover-35b-a3b-preview-Q3_K_M-GGUF

## Resumen

Clover-35B-A3B-Preview Q3_K_M es una cuantización GGUF de tipo imatrix del modelo Clover-35B-A3B-Preview, un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La publicación en Hugging Face corre a cargo del usuario jx25520, que distribuye esta variante cuantizada a Q3_K_M con un tamaño de repositorio de 16,8 GB, pensada para ejecutarse en llama.cpp.

El modelo está orientado a cargas conversacionales y de razonamiento con soporte de tool calling, y la model card reporta mediciones propias en un único DGX Spark con decodificación especulativa de tipo self, obteniendo 75,0 % en BFCL 40, 72,0 % en GPQA 50 y una velocidad de decodificación que escala de 63 a 149 tokens por segundo según la longitud de salida. Su relevancia práctica radica en que comprime un MoE de 35B en un archivo de 16 GB manteniendo una tasa de aceptación del borrador del 61 % en generaciones largas.

La licencia declarada es "other" y no se especifican los idiomas soportados en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts); detalles internos no disponibles |
| Parametros totales | 34.661.350.848 (aproximadamente 35B) |
| Parametros activos | aproximadamente 3B (según el nombre del modelo, "A3B") |
| Longitud de contexto | no disponible en la model card; el ejemplo de servido usa `-c 16384` |
| Tipos de cuantizacion | Q3_K_M con imatrix (esta variante); el autor publica una batería de cuatro cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Clover-35B-A3B-Preview, un transformer de tipo Mixture of Experts con 34.661.350.848 parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura "A3B" del identificador. La información disponible no detalla el número de expertos, la política de enrutamiento, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineación.

La innovación destacable de esta publicación es la cuantización Q3_K_M generada con imatrix (matriz de importancia) para llama.cpp, que reduce el modelo a 16 GB. La model card reporta el uso de decodificación especulativa con `--spec-type self`, un modo en el que el propio modelo actúa como borrador; las mediciones indican que la tasa de aceptación del borrador crece con la longitud de la generación, pasando del 21 % a 512 tokens de salida al 29 % a 2.048 tokens y al 61 % a 8.000 tokens.

## Capacidades

- Generación de texto conversacional y de formato largo (ensayos), con rendimiento medido hasta 8.000 tokens de salida.
- Razonamiento científico y respuesta a preguntas de dominio: 72,0 % en GPQA 50 según la model card.
- Tool calling / function calling: 75,0 % en BFCL 40.
- Codificación: resultado de 3/40 en el conjunto bcb40 (codificación difícil), lo que indica un rendimiento limitado en tareas de código exigentes.
- Decodificación especulativa self-speculative integrada en llama.cpp (`--spec-type self`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think), visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional de formato largo: el modelo mantiene velocidades de decodificación crecientes con la longitud de salida (63 tok/s a 512 tokens, 149 tok/s a 8.000 tokens) gracias a la aceptación del 61 % del borrador especulativo, lo que lo hace adecuado para generar informes o ensayos extensos en una sola pasada.
- Automatización de llamadas a herramientas en agentes: con un 75,0 % en BFCL 40, puede integrarse en flujos donde el modelo decide qué función invocar y con qué argumentos, por ejemplo en pipelines de automatización interna o asistentes con acceso a API.
- Preguntas y respuestas de dominio científico: el 72,0 % en GPQA 50 lo sitúa como opción para asistentes de consulta técnica en entornos de investigación donde se requiere razonamiento de nivel graduado.
- Despliegue en hardware de gama única: al ocupar 16 GB en Q3_K_M, cabe en una GPU de 24 GB (RTX 4090) o en un nodo compacto como el DGX Spark usado en las mediciones, lo que permite servir el modelo en local sin infraestructura de clúster.
- Procesamiento por lotes de documentos con contexto de 16K: el ejemplo de servido con `-c 16384` permite resumir o extraer información de documentos largos en una única ventana.
- Evaluación comparativa de cuantizaciones: el autor publica una batería de cuatro variantes en el dataset jx25520/clover-35b-quant-battery, útil para equipos que necesitan elegir el equilibrio entre tamaño y calidad antes de desplegar.
- Prototipado de agentes multi-paso en local: la combinación de tool calling, razonamiento y ejecución en llama.cpp permite iterar sobre diseños de agentes sin coste de API.

## Benchmarks y rendimiento

Mediciones reportadas por el autor en un único DGX Spark con llama.cpp, `--spec-type self`, temperatura 0 y concurrencia 1:

| Suite | Resultado | Decodificación media |
|---|---|---|
| BFCL 40 (tool calling) | 75,0 % | 110,7 tok/s |
| GPQA 50 (ciencia) | 72,0 % | 109,0 tok/s |
| bcb40 (codificación difícil) | 3/40 | 98,5 tok/s |

Barrido de generación larga (ensayos):

| Tokens de salida | Velocidad | Aceptación del borrador |
|---|---|---|
| 512 | 63 tok/s | 21 % |
| 2.048 | 81 tok/s | 29 % |
| 8.000 | 149 tok/s | 61 % |

No se han publicado resultados de benchmarks en la información disponible para comparar con modelos de referencia externos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,8 GB para el archivo Q3_K_M, más la caché KV correspondiente al contexto configurado (16.384 tokens en el ejemplo de servido).
- GPU recomendadas: el autor mide en un DGX Spark; por tamaño, el modelo cabe en GPUs de 24 GB como la RTX 4090 o la RTX 3090, y en GPUs de centro de datos como A100 40/80 GB o H100.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más de VRAM; en tarjetas de 16 GB el margen es muy ajustado al añadir la caché KV.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de decodificación especulativa `--spec-type self`. El repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: 98,5 a 110,7 tok/s en tareas cortas y hasta 149 tok/s en generaciones de 8.000 tokens, según las mediciones del autor en DGX Spark con concurrencia 1.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clover-35B-A3B-Preview Q3_K_M (esta variante) | 35B totales / ~3B activos | no disponible (ejemplo con 16K) | other | GGUF en Hugging Face |
| Clover-35B-A3B-Preview (modelo base) | 35B totales / ~3B activos | no disponible | other | Hugging Face |
| Otras cuantizaciones de la batería del autor | 35B totales / ~3B activos | no disponible | other | GGUF en Hugging Face |

## Limitaciones y advertencias

- Rendimiento en codificación muy bajo: 3/40 en bcb40, por lo que no es adecuado para tareas de programación exigentes.
- La cuantización Q3_K_M introduce pérdida de precisión frente al modelo base en BF16; el autor no publica la degradación respecto al original.
- Licencia "other": es necesario revisar los términos del modelo base Clover/Clover-35B-A3B-Preview antes de cualquier uso comercial.
- Los benchmarks proceden de un único entorno (DGX Spark, llama.cpp, temperatura 0, concurrencia 1) y no han sido verificados de forma independiente.
- Idiomas soportados no declarados: no se puede asumir un buen rendimiento fuera del inglés.
- Riesgo de alucinación no cuantificado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.
- La longitud de contexto real del modelo base no está documentada; el valor de 16.384 del ejemplo de servido es una configuración de llama.cpp, no una especificación del modelo.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/jx25520/clover-35b-a3b-preview-Q3_K_M-GGUF
- Modelo base: https://huggingface.co/Clover/Clover-35B-A3B-Preview
- Dataset con resultados de la batería de cuantizaciones: https://huggingface.co/datasets/jx25520/clover-35b-quant-battery
