# aidevgen/Pomelo-Qwen4-35B-A3B-GGUF

## Resumen

Pomelo es una cuantización GGUF en dos particiones del modelo Qwen/Qwen4-35B-A3B, publicada por aidevgen como variante de investigación (`R1-B` en sus notas internas). Se trata de un modelo de arquitectura MoE con 56.376.690.560 parámetros totales en el checkpoint base y 35B/A3B en la denominación del autor, orientado a inferencia local en CPU mediante llama.cpp e ik_llama.cpp.

La relevancia de esta ficha es acotada: el propio autor declara explícitamente que Pomelo fue evaluado frente a su candidato finalista de CPU (Mango) y **no fue elegido**, por lo que no lo recomienda para producción. Se mantiene público por transparencia investigadora, ya que fue el candidato de CPU con mejor calidad medida en su ronda (menor KL y sin pérdida de precisión estadísticamente significativa), pero su velocidad quedó un 7,1 % por debajo de Mango, lo que incumplió la regla de decisión preinscrita.

La receta de cuantización es mixta y protege más bytes de lectura frecuente en precisión alta que Yuzu: `dn_in` (DeltaNet-in-projection) y `hc` (hyper-connection mixers) en Q4_K, `attn` en Q6_K, `head` en Q4_K, y `ssm_out` más `shexp` (shared-expert) en Q8_0 original. Los expertos enrutados no se modifican respecto a la publicación original de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes DeltaNet, hyper-connections y SSM (nombre de arquitectura GGUF: `qwen4exp`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); denominación comercial 35B |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de ejecución usa `-c 8192` |
| Tipos de cuantizacion | GGUF mixto: Q4_K (`dn_in`, `hc`, `head`), Q6_K (`attn`), Q8_0 (`ssm_out`, `shexp`); expertos enrutados sin cambios respecto al release original |
| Idiomas soportados | Inglés (`en`) |
| Licencia | aidevgen-community-license-1.0 (`license: other`) |
| Formato de pesos | GGUF en 2 particiones (22,79 GB + 11,52 GB; ~34,3 GB totales) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura MoE con 56,4 mil millones de parámetros totales y 3 mil millones activos por token, e incorpora bloques DeltaNet (`dn_in`), hyper-connections (`hc`), proyecciones de atención (`attn`), salida SSM (`ssm_out`) y expertos compartidos (`shexp`). Pomelo no reentrena el modelo: es una cuantización de ese checkpoint base con una receta mixta por tipo de tensor, en la que los tensores leídos con más frecuencia se mantienen en Q6_K o Q8_0 y el resto en Q4_K, mientras los expertos enrutados conservan la cuantización del release original de Unsloth.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre fases de RLHF o DPO del modelo base en la documentación proporcionada. La innovación técnica destacable de esta publicación es la propia receta de cuantización con `imatrix` (etiqueta presente en el repositorio) y la evaluación rigurosa frente al original: KLD medio de 0,0804 y 89,06 % de coincidencia en el token top-1, el valor más bajo de todos los candidatos de CPU medidos en esa ronda.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a preguntas de cultura general y conocimiento: en la prueba de 300 preguntas del autor obtiene 97,7 % de acierto frente al 96,0 % del archivo original.
- Decodificación especulativa mediante MTP (multi-token prediction) con vocabulario de borrador de 65.536 tokens (`draft_vocab_65536.txt`), soportada por el motor de aidevgen e ik_llama.cpp.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y servidor HTTP vía `llama-server` con plantilla Jinja (`--jinja`).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Evaluación comparativa de recetas de cuantización: Pomelo sirve como referencia reproducible para medir el compromiso calidad-velocidad de una receta mixta Q4_K/Q6_K/Q8_0 frente a alternativas como Mango o Yuzu, usando su KLD de 0,0804 y su throughput de 18,55 tok/s como puntos de comparación.
- Investigación sobre inferencia MoE en CPU: permite estudiar el coste en bytes por token (2,32 GB/token frente a 2,10 GB/token de Mango) y validar modelos analíticos de coste de lectura de tensores en arquitecturas con DeltaNet y SSM.
- Servidor local de chat en inglés para pruebas de desarrollo: con `llama-server` y contexto de 8192 tokens se puede levantar una API compatible con OpenAI en `127.0.0.1:8080` para prototipos de aplicaciones conversacionales.
- Banco de pruebas de decodificación especulativa MTP: su configuración con `--spec-type draft-mtp`, `--spec-draft-n-max 1` y vocabulario de borrador reducido permite experimentar con técnicas de aceleración sobre modelos MoE de gran tamaño.
- Validación de motores de inferencia (llama.cpp b12969+ e ik_llama.cpp): útil para comprobar compatibilidad de la arquitectura `qwen4exp` y de las variables de optimización `AIDEV_*` en distintas plataformas.
- Referencia académica de transparencia en publicación de modelos: documenta un caso completo de regla de decisión preinscrita (intervalo de confianza de precisión y umbral de velocidad del 97 %) aplicada a la selección de artefactos cuantizados.

## Benchmarks y rendimiento

| Metrica | Pomelo | Mango (referencia) | Notas |
|---|---|---|---|
| KLD medio vs. original | 0,0804 | 0,099 | Menor es mejor; Pomelo es el mejor de la ronda |
| Coincidencia token top-1 | 89,06 % | No disponible | Frente al archivo original |
| Precisión en 300 preguntas | 97,7 % | No disponible | Original: 96,0 %; +1,67 puntos, IC 95 % [+0,00, +3,67], McNemar p = 0,125 (no significativo) |
| Velocidad CPU (Ryzen 9 5900X, ik_llama.cpp + MTP 1) | 18,55 tok/s | 19,97 tok/s | Medición consecutiva en la misma sesión; Pomelo rinde un 7,1 % menos |
| Bytes por token leídos | 2,32 GB | 2,10 GB | Coherente con el modelo de coste del autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Descarga y almacenamiento: ~34,3 GB en dos archivos GGUF (22,79 GB + 11,52 GB); ambos deben estar en la misma carpeta.
- Inferencia en CPU: es el escenario principal documentado; el autor midió 18,55 tok/s en un Ryzen 9 5900X con ik_llama.cpp y decodificación especulativa MTP de 1 token.
- VRAM: no disponible; la configuración de referencia usa `-ngl 0` (sin capas en GPU) y `-dev none`, es decir, ejecución íntegra en CPU con `per_layer_token_embd.weight` fijado en CPU.
- GPU recomendadas: no disponibles para esta variante; el autor remite a Cherry (variante GPU) para ese caso de uso.
- Opciones de despliegue: llama.cpp b12969 o superior, ik_llama.cpp, y el motor de aidevgen (lanzador para Windows y Linux con variables `AIDEV_*` de optimización). El lanzador no selecciona Pomelo automáticamente al ser una variante de investigación.
- Contexto máximo en el ejemplo: `-c 8192` con `-np 1` y `--jinja`; no se documenta una longitud de contexto mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| Pomelo-Qwen4-35B-A3B-GGUF | 56,4B totales / 3B activos | No disponible | KLD 0,0804; 97,7 % en 300 preguntas; 18,55 tok/s en CPU | aidevgen-community-license-1.0 | Variante de investigación, no recomendada para producción |
| Mango-Qwen4-35B-A3B-GGUF | Mismo base (56,4B / 3B) | No disponible | KLD 0,099; 19,97 tok/s en CPU | aidevgen-community-license-1.0 | Finalista elegido para CPU |
| Yuzu-Qwen4-35B-A3B-GGUF | Mismo base (56,4B / 3B) | No disponible | No disponible | aidevgen-community-license-1.0 | Variante de la misma ronda, con menos tensores en precisión alta |
| Cherry-Qwen4-35B-A3B-GPU-GGUF | Mismo base (56,4B / 3B) | No disponible | No disponible | aidevgen-community-license-1.0 | Variante orientada a GPU |

## Limitaciones y advertencias

- El autor indica explícitamente que esta variante **no está recomendada para producción** y que el lanzador de aidevgen no la selecciona; para uso diario remite a Mango (CPU), Cherry (GPU) o Durian (sin censura).
- Licencia `aidevgen-community-license-1.0` (etiqueta `other`): es necesario revisar el archivo `LICENSE` del repositorio antes de cualquier uso comercial, ya que no es una licencia estándar permisiva.
- Solo soporta inglés según los metadatos; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación no cuantificado en la información disponible; la única evaluación de precisión es la prueba interna de 300 preguntas del autor, con diferencia no estadísticamente significativa frente al original.
- Rendimiento en CPU un 7,1 % inferior a Mango, consecuencia directa de leer 2,32 GB/token frente a 2,10 GB/token.
- La decisión de descarte se basa en una regla preinscrita con umbral de velocidad del 97 %; la precisión pasó el criterio pero la velocidad no (85-86 % de Mango).
- Requiere llama.cpp b12969 o superior para cargar la arquitectura `qwen4exp`; versiones anteriores no son compatibles.
- El contexto de ejemplo es de 8192 tokens; no se documenta la longitud máxima real del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Pomelo-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante recomendada para CPU (Mango): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante GPU (Cherry): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Variante sin censura (Durian): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Variante de la misma ronda (Yuzu): https://huggingface.co/aidevgen/Yuzu-Qwen4-35B-A3B-GGUF
- Motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine
- Releases del motor: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Web del autor: https://aidevgen.org
