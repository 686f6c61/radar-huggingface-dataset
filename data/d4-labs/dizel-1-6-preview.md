# D4-Labs/Dizel-1.6-Preview

## Resumen

Dizel 1.6 Preview (M1) es un modelo de lenguaje causal con arquitectura de mezcla de expertos (MoE) dispersa, desarrollado desde cero por D4-Labs (D4niel-dev). Se distribuye como checkpoints nativos de PyTorch y como archivos GGUF en F16 para su uso con Ollama y llama.cpp. Segun la model card, se trata de una vista previa de investigacion con ajuste fino supervisado (SFT) temprano sobre la arquitectura Dizel 1.6 MoE, y no de un asistente listo para produccion.

El modelo cuenta con 435.284.736 parametros totales y aproximadamente 294 millones de parametros activos por token, gracias al enrutamiento top-2 sobre 4 expertos. Emplea un decoder-only Transformer con 20 capas, tamano oculto de 768, atencion con 12 cabezas y 6 cabezas KV (GQA), normalizacion RMSNorm y codificacion posicional RoPE con theta 10.000. La longitud de contexto es de 2.048 tokens y el vocabulario es el tokenizador ByteLevel BPE de Qwen2.5, con 151.936 tokens, con formato ChatML.

Su relevancia actual radica en que es un experimento abierto y de licencia Apache 2.0 que explora el diseno MoE de bajo coste computacional: con un 35% menos de parametros activos que el anterior Dizel 1.5 denso de 455M, duplica su tasa de acierto en el benchmark propio core-v4 (33,54% frente a 14,91%). Es util para quienes investigan arquitecturas MoE pequenas y despliegues locales, no como sustituto de modelos de miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa (4 expertos enrutados, top-2, enrutamiento softmax dropless); layout GGUF `llama` con `expert_count=4` y `expert_used_count=2` |
| Parametros totales | 435.284.736 |
| Parametros activos | ~293,7M por token (top-2 de 4 expertos) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | F16 con normas y enrutadores MoE en F32 y embeddings atados; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`, checkpoints completos con optimizador), GGUF F16 (para Ollama y llama.cpp) |

Otros datos de arquitectura: 20 capas, tamano oculto 768, 12 cabezas de atencion con 6 cabezas KV (GQA), dimension de cabeza 64, feed-forward de experto SwiGLU con 1.536 unidades por experto, RMSNorm con `eps=1e-6`, RoPE con theta 10.000, vocabulario de 151.936 tokens (Qwen2.5 ByteLevel BPE) y formato ChatML. Solo modalidad de texto.

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only con mezcla de expertos dispersa. Cada capa contiene 4 expertos SwiGLU enrutados de 1.536 unidades, de los que se activan 2 por token mediante enrutamiento softmax dropless con renormalizacion top-k. La atencion usa GQA (12 cabezas de consulta, 6 de clave/valor) con dimension de cabeza 64, y la normalizacion es RMSNorm. Los pesos se entrenaron desde cero: no es un ajuste fino de Llama ni de Qwen, aunque reutiliza el vocabulario BPE de Qwen2.5 y el formato ChatML. Los GGUF exportados adoptan el identificador de arquitectura `llama` para poder ejecutarse en Ollama y llama.cpp.

La informacion disponible no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset. Se sabe que la version publicada es una vista previa de investigacion con SFT temprano, con dos checkpoints: paso 6.000 (perdida de validacion 1,8160, mejor rendimiento general y conversacional) y paso 2.000 (perdida 1,8409, mejor en codigo y recuperacion de memoria). No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. Los archivos GGUF incluyen normas y enrutadores en F32 y embeddings atados.

## Capacidades

- Generacion de texto conversacional en ingles con formato ChatML y soporte de conversaciones multi-turno.
- Razonamiento basico y respuesta a preguntas de conocimiento general, con resultados limitados en las pruebas del autor.
- Generacion de codigo: es la categoria mas fuerte del modelo, con un 60-65% de acierto en el benchmark propio.
- Seguimiento de formato e instrucciones estructuradas (formatting), con un 53,33% de acierto.
- Recuperacion de memoria tipo bAbI en contextos cortos, con resultados bajos (16,67-25%).
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling, uso como agente, modo de razonamiento extendido, vision ni audio.

## Casos de uso

- Investigacion de arquitecturas MoE pequenas: sirve como banco de pruebas reproducible para estudiar enrutamiento top-2, equilibrio de expertos y coste por token en un modelo de 435M parametros con licencia permisiva.
- Prototipado local de asistentes conversacionales en ingles: con 836 MB en F16 y 2.048 tokens de contexto, se puede ejecutar en Ollama en equipos modestos para validar flujos de chat antes de migrar a modelos mayores.
- Generacion de codigo en entornos de prueba: su mejor categoria es coding (60-65%), por lo que es adecuado para autocompletar fragmentos o generar funciones cortas en herramientas internas de desarrollo, siempre con revision humana.
- Evaluacion comparativa de pipelines de inferencia: al distribuirse en GGUF F16 compatible con llama.cpp y Ollama, permite medir latencia y throughput de despliegues locales y comparar con modelos de referencia.
- Educacion y docencia: su tamano reducido y su licencia Apache 2.0 facilitan su uso en cursos sobre transformers, MoE y tokenizacion BPE sin necesidad de infraestructura GPU dedicada.
- Pruebas de formato y plantillas ChatML: util para validar sistemas de prompts y plantillas de chat en pipelines que luego se aplicaran a modelos mayores con el mismo tokenizador.

## Benchmarks y rendimiento

Resultados del benchmark propio `core-v4` (161 casos, temperatura 0,2, top_p 1,0, max_tokens 256):

| Metrica (`core-v4`) | 1.6 Preview (`:latest`) | 1.6 Preview (`:old`) | 1.5 SFT | 1.5 Distill |
|---|---:|---:|---:|---:|
| Activos / totales | 294M / 435M | 294M / 435M | 455M denso | 455M denso |
| Aprobados (de 161) | 54 | 48 | 24 | 24 |
| Tasa de aprobado | 33,54% | 29,81% | 14,91% | 14,91% |
| Puntuacion media | 34,44% | 30,82% | 16,06% | 15,93% |
| Conversacion | 40,87% | 24,12% | 16,19% | 14,14% |
| Codigo | 60,00% | 65,00% | 45,00% | 45,00% |
| Formato | 53,33% | 53,33% | 33,33% | 26,67% |
| Razonamiento | 20,14% | 21,55% | 5,70% | 5,41% |
| Memoria | 16,67% | 25,00% | 0,00% | 16,67% |

Baseline de modelos mayores en Ollama sobre `core-v3` (103 casos, suite anterior):

| Metrica (`core-v3`) | `lfm3:latest` (1,1 GB) | `gemma4:e2b` (4,6 GB) | `lfm3-omni:latest` (2,0 GB) |
|---|---:|---:|---:|
| Aprobados (de 103) | 76 | 77 | 88 |
| Tasa de aprobado | 73,79% | 74,76% | 85,44% |
| Puntuacion media | 73,85% | 74,75% | 85,82% |
| Conversacion | 82,19% | 74,98% | 83,58% |
| Codigo | 70,00% | 65,00% | 100,00% |
| Formato | 60,00% | 73,33% | 93,33% |
| Razonamiento | 70,59% | 76,47% | 73,53% |
| Memoria | 100,00% | 100,00% | 100,00% |

No se han publicado resultados de benchmarks estandar independientes (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras de razonamiento del autor mencionan MMLU, ARC-Easy, GSM8K y bAbI integrados en `core-v4`, pero sin desglose publico.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB para el GGUF F16 (836 MB de pesos mas overhead de contexto); el checkpoint PyTorch completo ocupa 4,87 GB por incluir pesos y estado del optimizador.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; tambien funciona en CPU mediante llama.cpp.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (RTX 3050, RTX 4060, RTX 4090) e incluso en equipos integrados.
- Opciones de despliegue: Ollama (`ollama run D4niel-dev/Dizel-1.6-Preview`), llama.cpp (`llama-cli` con el GGUF F16), y carga de los checkpoints `.pt` con PyTorch.
- Parametros de muestreo recomendados por el autor: `temperature=0.7`, `top_p=0.9`, `repeat_penalty=1.1`, contexto `-c 2048`; si el modelo repite, bajar temperatura o subir la penalizacion por repeticion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos/token | Contexto | Licencia | Rendimiento (`core-v4`/`core-v3`) |
|---|---|---:|---:|---|---|
| Dizel 1.6 Preview | 435M | ~294M | 2.048 | Apache 2.0 | 33,54% (`core-v4`) |
| Dizel 1.5 SFT | 455M denso | 455M | no disponible | no disponible | 14,91% (`core-v4`) |
| `lfm3:latest` | no disponible | no disponible | no disponible | no disponible | 73,79% (`core-v3`) |
| `gemma4:e2b` | no disponible | no disponible | no disponible | no disponible | 74,76% (`core-v3`) |
| `lfm3-omni:latest` | no disponible | no disponible | no disponible | no disponible | 85,44% (`core-v3`) |

La comparacion entre suites no es directa: `core-v4` anade 58 casos mas dificiles de MMLU, ARC-Easy, GSM8K y bAbI respecto a `core-v3`. En cualquier caso, Dizel 1.6 Preview queda por debajo de los modelos de referencia de mayor tamano en razonamiento y conocimiento general, aunque se acerca en codigo (60-65% frente a 65-70% de los baselines en la suite anterior).

## Limitaciones y advertencias

- Es una vista previa de investigacion con SFT temprano; el propio autor indica que no es un asistente de produccion.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Contexto muy limitado (2.048 tokens), insuficiente para documentos largos o conversaciones extensas.
- Riesgo elevado de repeticion en la generacion; requiere ajuste de temperatura y penalizacion por repeticion.
- Razonamiento y conocimiento general debiles: 20,14% en razonamiento y 16,67% en memoria en `core-v4`.
- Riesgo de alucinacion alto por su tamano y por el limitado ajuste; no debe usarse como fuente de hechos sin verificacion.
- No se documentan sesgos especificos ni filtros de seguridad; el contenido generado debe revisarse.
- Licencia Apache 2.0 permisiva para uso comercial, pero sin garantias de calidad ni soporte.
- Los benchmarks son propios del autor y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/D4-Labs/Dizel-1.6-Preview
- Repositorio GitHub: https://github.com/D4niel-dev/Dizel
- Perfil del autor en Hugging Face: https://huggingface.co/D4-Labs
- Perfil del autor en GitHub: https://github.com/D4niel-dev
- Logo del modelo: https://raw.githubusercontent.com/D4niel-dev/Dizel/main/docs/assets/eval/dizel-wordmark.png?v=2
- Grafico de comparacion de columnas: https://raw.githubusercontent.com/D4niel-dev/Dizel/main/docs/assets/eval/v16-preview-columns.png?v=3
- Grafico de desglose por categoria: https://raw.githubusercontent.com/D4niel-dev/Dizel/main/docs/assets/eval/v16-preview-grouped.png?v=3
