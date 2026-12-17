# ChiTako/llm-jp-4.1-8b-thinking-rl-m11-della-synergy

## Resumen

`llm-jp-4.1-8b-thinking-rl-m11-della-synergy` es un checkpoint intermedio de 8,59 mil millones de parámetros publicado por el usuario ChiTako sobre el modelo base `llm-jp/llm-jp-4.1-8b-thinking`. Se construye mediante una fusión de tres checkpoints especializados (RL balanceado `rl-v4`, especialización en control de terminal y especialización en herramientas de negocio) aplicando una técnica propietaria denominada `synergy_3way`, que combina anclaje estricto de `rl-v4`, poda DELLA, ortogonalización selectiva de interferencias negativas y proyección de soporte en `bfloat16`, todo ello sin entrenamiento adicional.

El modelo está orientado a tareas de uso de herramientas (tool calling), razonamiento matemático y operación de terminal, con soporte declarado para japonés e inglés. Su relevancia radica en que demuestra que la fusión de modelos especializados puede superar al modelo base en dominios concretos (87,50 % en herramientas de negocio, Math500 de 0,690) sin coste de entrenamiento, aunque con degradación en razonamiento general y código.

El autor lo marca explícitamente como un checkpoint en desarrollo, no una versión final, por lo que sus especificaciones y rendimiento pueden cambiar sin aviso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only), 32 capas |
| Parametros totales | 8.590.200.832 (8,59 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens (configurado en el ejemplo de vLLM con `--max-model-len 65536`) |
| Tipos de cuantizacion | No disponible (pesos publicados en `bfloat16`) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (9 shards, ~17 GB, `bfloat16`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Llama (`LlamaForCausalLM`) con 32 capas y 8,59 mil millones de parámetros en precisión `bfloat16`. El modelo parte de `llm-jp/llm-jp-4.1-8b-thinking`, un modelo con modo de razonamiento (etiquetas think) desarrollado por LLM-jp, y hereda su plantilla de chat (`chat_template.jinja`, md5 `85a654879f153ec4216bbcc935c799df`) sin modificaciones.

El entrenamiento no incluye ajuste adicional sobre el modelo base: se trata de una fusión de tres checkpoints especializados derivados del mismo SFT base (`A''`). La técnica `synergy_3way` combina un anclaje estricto al checkpoint `rl-v4`, poda DELLA (que elimina direcciones de peso redundantes), ortogonalización selectiva únicamente de las interferencias negativas entre checkpoints y una proyección de soporte en `bfloat16` con una tasa de supervivencia de norma del 100,0 %. No se dispone de datos sobre el número de tokens, composición del dataset ni uso de RLHF/DPO en las etapas previas de los checkpoints fusionados.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Modo de razonamiento extendido (etiquetas think) heredado del modelo base.
- Uso de herramientas y function calling, con parser `openai` compatible con vLLM (`--enable-auto-tool-choice --tool-call-parser openai`).
- Razonamiento matemático competitivo: Math500 de 0,690, el mejor valor de la familia según el autor.
- Operación de terminal y tareas agénticas de múltiples pasos (evaluado en benchmarks de control de terminal).
- Evaluación de relevancia en llamadas a funciones (BFCL Irrelevance de 0,910, el mejor valor empatado de la familia).
- Capacidades de agente con razonamiento multi-paso, orientadas a flujos de trabajo con herramientas de negocio.
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Automatización de flujos de trabajo con herramientas de negocio: el modelo alcanza el 87,50 % en la evaluación de herramientas de negocio limpia (360 episodios), por encima del SFT base (86,11 %), lo que lo hace adecuado para asistentes que encadenan llamadas a APIs internas con validación de argumentos.
- Agentes de operación de terminal: con un 53,04 % en tareas de terminal no duplicadas (frente al 43,48 % de `rl-v4`), puede emplearse en agentes que ejecutan comandos shell en entornos aislados para tareas de administración o diagnóstico.
- Razonamiento matemático asistido: el Math500 de 0,690 permite usarlo como componente de resolución de problemas matemáticos en pipelines educativos o de verificación simbólica, siempre con revisión humana.
- Asistentes conversacionales en japonés: el modelo conserva la plantilla de chat original y el soporte de japonés del base, siendo apto para atención al cliente en japonés con contexto de hasta 65.536 tokens.
- Enrutamiento y filtrado de llamadas a funciones: el BFCL Irrelevance de 0,910 lo hace útil como capa de decisión que determina cuándo no invocar una herramienta, reduciendo llamadas erróneas en sistemas de function calling.
- Evaluación comparativa de técnicas de fusión: al ser un checkpoint intermedio con benchmarks publicados frente a `rl-v4` y `rl-m4-della`, sirve como referencia para investigar el equilibrio entre especialización y capacidades generales en fusiones DELLA.

## Benchmarks y rendimiento

| Benchmark | SFT base (`A''`) | `rl-v4` | `rl-m4-della` | `rl-m11-della-synergy` |
|---|---:|---:|---:|---:|
| Terminal 64K x3 (348 eps) | 56,32 % | 57,47 % | — | — |
| Terminal no duplicado s3 (115 tareas) | — | 43,48 % (AL2 18,3 %) | 54,78 % (AL2 26,7 %) | 53,04 % (AL2 23,3 %) |
| Herramientas de negocio x3 (360 eps) | 86,11 % | 85,00 % | 84,72 % (BL2 86,7 %) | 87,50 % (89,4/85,6) |
| Cyber `CY1s0` x3 (165 eps) | 0,00 % | 1,21 % (2/165) | — | — |
| BFCL 800 (Irrelevance) | 0,752 | 0,737 (0,903) | 0,743 (0,890) | 0,741 (0,910) |
| Math500 `[high]` | 0,640 | 0,640 | 0,660* | 0,690* |
| GPQA Diamond `[high]` | 0,537 | 0,540 | 0,570* | 0,490* |
| LiveCodeBench v6 `[high]` | 0,403 | 0,383 | 0,380* | 0,340* |
| tau2-bench retail | 21,7 | 24,7 | — | — |
| MT-Bench JA (x3) | 7,27 | 7,294 | — | — |

Los valores con asterisco corresponden a una única semilla y son orientativos, según indica el autor; `A''` y `rl-v4` son medias de varias semillas. Todas las evaluaciones se realizaron en entorno de contenedor aislado (`HARBOR_REUSE=0`) sin errores de infraestructura.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: alrededor de 17-18 GB solo para pesos, más overhead de KV cache; con 65.536 tokens de contexto el consumo crece de forma notable, por lo que se recomienda GPU con 40-80 GB para contexto completo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para servir con contexto largo y lotes concurrentes.
- En GPU de consumo: cabe en RTX 4090 (24 GB) en `bfloat16` con contexto moderado; para contexto máximo sería necesario cuantizar a 8 o 4 bits, aunque el autor no publica versiones cuantizadas.
- Opciones de despliegue: vLLM (documentado en la model card con `--dtype bfloat16 --max-model-len 65536 --enable-auto-tool-choice --tool-call-parser openai --trust-remote-code`); también compatible con llama.cpp, Ollama y TGI al ser un `LlamaForCausalLM` estándar en safetensors, aunque no están verificados por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Herramientas negocio | Math500 | GPQA | LiveCodeBench | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| `rl-m11-della-synergy` (este) | 8,59 B | 65.536 | 87,50 % | 0,690 | 0,490 | 0,340 | Apache 2.0 |
| `rl-m4-della` | 8,59 B | 65.536 | 84,72 % | 0,660 | 0,570 | 0,380 | Apache 2.0 |
| `rl-v4` | 8,59 B | 65.536 | 85,00 % | 0,640 | 0,540 | 0,383 | Apache 2.0 |
| `llm-jp-4.1-8b-thinking` (base) | 8,59 B | 65.536 | 86,11 % | 0,640 | 0,537 | 0,403 | Apache 2.0 |

La comparativa se limita a la propia familia de checkpoints del autor, ya que no se proporcionan datos frente a modelos externos de otros desarrolladores.

## Limitaciones y advertencias

- Checkpoint intermedio en desarrollo activo: el autor advierte de que no es una versión final y que las especificaciones pueden cambiar sin aviso.
- Degradación en razonamiento general y código: GPQA Diamond cae a 0,490 (frente a 0,537 del base y 0,570 de `rl-m4-della`) y LiveCodeBench v6 a 0,340 (frente a 0,403 del base); no es recomendable para tareas de programación o razonamiento científico general.
- Los resultados de Math500, GPQA y LiveCodeBench son de una sola semilla, por lo que su fiabilidad estadística es limitada.
- Soporte lingüístico restringido a japonés e inglés; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Riesgo de alucinación inherente a modelos de 8B sin datos específicos de mitigación publicados; en tareas de uso de herramientas conviene validar argumentos y resultados.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo deriva de `llm-jp-4.1-8b-thinking` y conviene verificar las condiciones del modelo base antes de desplegarlo en producción.
- El uso de `--trust-remote-code` en vLLM implica ejecutar código del repositorio; debe revisarse antes de desplegar en entornos sensibles.
- No se publican versiones cuantizadas oficiales, lo que limita el despliegue en hardware de consumo con contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChiTako/llm-jp-4.1-8b-thinking-rl-m11-della-synergy
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- Checkpoint hermano `rl-v4`: https://huggingface.co/ChiTako/llm-jp-4.1-8b-thinking-rl-v4
- Checkpoint hermano `rl-m4-della`: https://huggingface.co/ChiTako/llm-jp-4.1-8b-thinking-rl-m4-della
