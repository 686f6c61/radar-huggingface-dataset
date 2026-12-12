# executionakata/Qwen4-35B-A3B-ja-kit

## Resumen

Qwen4-35B-A3B-ja-kit es un conjunto de artefactos ligeros de optimización para japonés publicados por el usuario executionakata sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo entrenado desde cero ni de un fine-tuning de los pesos del modelo base: el paquete incluye cabeceras de salida independientes (denominadas Strata), adaptadores LoRA de rango 1 en F32 para llama.cpp, sondas calibradas en formato .npz, tablas de logit_bias para uso en tiempo de ejecución y scripts de línea de comandos. El objetivo declarado es mejorar el comportamiento en japonés y reducir la fuga de caracteres y texto en chino, un problema recurrente en modelos multilingües de origen chino cuando se les pide generar japonés.

El repositorio pesa 3,8 GB y se distribuye bajo licencia Apache-2.0. La model card reporta un total de 79.872 millones de parámetros en los tensores safetensors asociados, aunque el nombre comercial del modelo base indica 35B con 3B activos, lo que sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 3.000 millones de parámetros activos por token. Los idiomas soportados declarados son japonés e inglés.

La relevancia actual del paquete radica en que aborda un problema muy concreto de producción: la contaminación cruzada entre japonés y chino en modelos Qwen, y lo hace sin necesidad de reentrenar el modelo base. Los artefactos se aplican sobre cuantizaciones GGUF ya existentes de Unsloth y de la variante Heretic-v2, de modo que un usuario puede descargar un GGUF estándar, añadir la cabecera Strata o el LoRA y obtener una salida japonesa más limpia con un coste de almacenamiento mínimo (menos de 400 MiB por cabecera y menos de 1 MiB por LoRA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) heredada del modelo base Qwen4-35B-A3B; el paquete añade cabeceras de salida independientes (Strata) y LoRA de rango 1 |
| Parametros totales | 79.872 millones (dato reportado en safetensors del repo); el modelo base se comercializa como 35B |
| Parametros activos | Aproximadamente 3.000 millones (según la denominación A3B del modelo base); no disponible el desglose exacto |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q6_K para cabeceras Strata; LoRA en F32; compatible con UD-IQ4_XS, UD-Q4_K_S, UD-Q4_K_XL, Q4 a BF16 y Q8_0 del modelo base |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cabeceras y CVEC), LoRA en GGUF, sondas en NPZ |

## Arquitectura y entrenamiento

El paquete no reentrena ni ajusta los pesos del modelo base. Lo que hace es sustituir o complementar la cabeza de salida del modelo mediante cabeceras Strata precalculadas en formato GGUF Q6_K, que incorporan una sonda invariante al bucle (loop-invariant probe) calibrada para dos configuraciones (lp=1 y lp=2). Estas cabeceras aplican una ponderación por importancia de los pesos Q6_K que, según la model card, reduce el RMSE de logits reales un 20,8 % frente a la cuantización RTN convencional. Además, realizan un zeroizado estricto de 53.492 filas del vocabulario, incluidas 252 prefixos UTF-8 estáticos incompletos, y un amortiguamiento condicionado de 92.205 filas de prosa inglesa, manteniendo 102.623 filas de japonés, código y tokens especiales bit a bit idénticas.

Complementariamente se distribuyen adaptadores LoRA de rango 1 en F32 que se aplican directamente en llama.cpp sin parchear, sobre cualquier cuantización del modelo base (desde Q4 hasta BF16). Las sondas .npz de 2048 dimensiones y 37 KiB contienen el segundo momento de activación necesario para construir las cabeceras ponderadas. El paquete incluye también tablas de logit_bias pregeneradas (unos 4,5 MB) que se aplican en tiempo de inferencia. La model card advierte que el zeroizado estricto devuelve logit = 0.0 en lugar de -inf, por lo que es obligatorio usar top_k=20 o min_p >= 0.01; los valores recomendados para el modo Thinking del modelo base son temperature=1.0, top_p=0.95, top_k=20, min_p=0.0 y repeat_penalty=1.0.

## Capacidades

- Generación de texto en japonés e inglés con supresión de fuga de caracteres chinos (el paquete se etiqueta explícitamente como no-zh-leak).
- Reducción medible de la perplejidad en prosa japonesa (novela) respecto al modelo base cuantizado: entre un 3,9 % y un 6,4 % según la variante y el lp.
- Reducción drástica del texto en inglés no solicitado en generación japonesa: de 1,24 a 0,58 tokens ingleses por cada 1.000 en la variante Track B, es decir, entre un 54 % y un 82 % menos.
- Eliminación completa de tokens prohibidos del Top-64 en las 5.994 posiciones evaluadas (0/5.994) en todas las variantes.
- Soporte de modo razonamiento (reasoning_budget_tokens configurable, probado con 4.096 tokens).
- Compatibilidad con llama.cpp, LM Studio y Ollama mediante los repositorios GGUF hermanos.
- Aplicación sobre cuantizaciones existentes sin reentrenar el modelo base.
- Dos perfiles diferenciados: Track A orientado a código y uso general, Track B orientado a chat, prosa y creación literaria en japonés (sin censura, según el autor).

## Casos de uso

- Atención al cliente en japonés: aplicar la cabecera Strata o el LoRA sobre un GGUF Q4 del modelo base permite desplegar un asistente conversacional que no mezcla caracteres chinos en las respuestas, un fallo frecuente y visible para el usuario final en modelos Qwen.
- Generación de código con comentarios en japonés: el perfil Track A mantiene el rendimiento en código (Top-1 del 99,0 % al 99,4 % frente al modelo base) mientras reduce la prosa inglesa no solicitada, lo que resulta útil en pipelines de CI/CD donde se generan parches y documentación en japonés.
- Creación literaria y escritura de ficción en japonés: el perfil Track B reduce la perplejidad en prosa novelística un 6,36 % y rebaja el inglés residual un 81,8 %, lo que lo hace adecuado para herramientas de asistencia a escritores que necesitan texto japonés sostenido y coherente.
- Evaluación de calidad de cuantizaciones: las sondas .npz y los scripts CLI permiten reproducir las métricas de Top-1, KL y perplejidad por perfil (code, english, agent, ja_novel) sobre cualquier cuantización, útil para equipos que comparan GGUF antes de fijar una versión en producción.
- Despliegue en hardware de consumo: al requerir menos de 400 MiB por cabecera y menos de 1 MiB por LoRA, un equipo con una única GPU consumer puede ejecutar el modelo base cuantizado (UD-Q4_K_XL, 11,52 GB) con la mejora japonesa aplicada sin ampliar la VRAM necesaria.
- Agentes multi-paso en japonés: el perfil Track A mantiene un Top-1 del 99,3 % al 99,5 % en el conjunto de evaluación de agente, lo que respalda su uso en flujos con tool calling donde el modelo debe encadenar acciones y devolver resultados en japonés.
- Localización de productos: equipos que traducen interfaces o documentación al japonés pueden usar el paquete para reducir la contaminación cruzada con chino sin cambiar de modelo base ni de infraestructura de inferencia.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto estándar Unsloth IQ4_NL PLE (UD-Q4_K_XL, 11,52 GB), evaluados con quant_quality.py en 5.994 posiciones y comparados contra el mismo modelo IQ4_NL sin artefactos:

| Condicion | code Top-1 / KL / PPL | english Top-1 / KL | agent Top-1 / KL | ja_novel PPL (mejora) | ingles por 1k tokens | Prohibidos Top-64 |
|---|---|---|---|---|---|---|
| Track A coding (lp=1) | 99,00 % / 0,00086 / 1,976 | 97,50 % / 0,00179 | 99,30 % / 0,00088 | 36,217 (-3,94 %) | 1,24 (-54,4 %) | 0 / 5.994 |
| Track A coding (lp=2) | 99,40 % / 0,00087 / 1,960 | 98,10 % / 0,00176 | 99,50 % / 0,00206 | 36,170 (-3,94 %) | 1,19 (-56,3 %) | 0 / 5.994 |
| Track B Heretic-v2 (lp=1) | 98,30 % / 0,00246 / 1,973 | 97,40 % / 0,00180 | 99,30 % / 0,00216 | 36,684 (-6,36 %) | 0,58 (-81,8 %) | 0 / 5.994 |

Resultados adicionales con la configuración de alta precisión Q8_0 PLE (21,76 GB): Track A alcanza KL = 0,00087 en código, mejora de perplejidad en novela japonesa de -3,92 % y -3,89 %, y completa 80/80 en opencode_ja_eval.py con 0 fugas de idioma extranjero en 10.000 tokens visibles, Suite C = 1,000, Suite R = 1,000 y 7/7 en pruebas de ida y vuelta de cadenas, Rust y compuestos japoneses. Track B con Q8_0 PLE logra perplejidad en novela de 36,754 (-6,27 %) y 0,38 tokens ingleses por 1.000 (-85,4 %), con 0 fugas extranjeras en 40 respuestas a 4 temperaturas y un texto largo de 14.506 caracteres.

## Requisitos de hardware

- VRAM estimada: el modelo base en UD-Q4_K_XL ocupa 11,52 GB; la configuración de alta precisión Q8_0 PLE ocupa 21,76 GB. Las cabeceras Strata añaden 397,85 MiB cada una y los LoRA menos de 1 MiB.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño de las cuantizaciones, un modelo Q4 de 11,52 GB encaja en GPUs consumer con 12-16 GB de VRAM; la configuración Q8_0 de 21,76 GB requiere GPUs de 24 GB o superiores.
- Cabe en GPU consumer: sí, en el caso de la cuantización Q4 (11,52 GB) en tarjetas de 12 GB o más. Para Q8_0 se necesita una GPU de 24 GB.
- Opciones de despliegue: llama.cpp (soporte nativo de --native-head-gguf, --lora y --cvec-mode), LM Studio y Ollama mediante los repositorios GGUF hermanos. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-kit (este) | 79.872 M reportados; ~3.000 M activos | No disponible | Artefactos de optimización japonesa sobre Qwen4-35B-A3B | Apache-2.0 | Hugging Face (repo de 3,8 GB) y GitHub |
| Qwen4-35B-A3B (modelo base) | ~35B, ~3B activos | No disponible | MoE generalista multilingüe | Apache-2.0 (según modelo base) | Hugging Face |
| Qwen4-35B-A3B-ja-coding-GGUF (Track A) | Igual que el base | No disponible | GGUF listo para ejecutar con perfil de código | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF (Track B) | Igual que el base | No disponible | GGUF listo para ejecutar con perfil de chat y prosa sin censura | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de la competencia en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El paquete no mejora las capacidades generales del modelo base: solo corrige sesgos de salida hacia el chino y ajusta la distribución de tokens en japonés. El conocimiento, el razonamiento y las capacidades del modelo subyacente no cambian.
- El zeroizado estricto devuelve logit = 0.0 en lugar de -inf, lo que puede permitir que tokens prohibidos aparezcan si no se activa top_k=20 o min_p >= 0.01. La configuración del sampler es obligatoria.
- La cabecera CVEC (cvec/qwen4_ja_project_gs.gguf) está desactivada por defecto y la model card advierte explícitamente de que no debe pasarse a llama.cpp.
- El perfil Track B se describe como sin censura, lo que puede producir contenido que no supere filtros de moderación en entornos de producción orientados al público.
- El modelo base es de origen chino y puede arrastrar sesgos culturales y políticos propios de su entrenamiento; el paquete no los corrige.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de veracidad en la información disponible.
- Los idiomas soportados se limitan a japonés e inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- La fecha de creación del repositorio (2026-12-06) y la denominación Qwen4-35B-A3B deben tomarse como datos de la model card; no se dispone de verificación independiente de los benchmarks reportados.
- El uso comercial está permitido por la licencia Apache-2.0, pero conviene verificar la licencia del modelo base y de las cuantizaciones Unsloth y Heretic-v2 sobre las que se aplican los artefactos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Código fuente y CLI (GitHub): https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
- GGUF hermano Track A (código y general): https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-coding-GGUF
- GGUF hermano Track B (chat y prosa sin censura): https://huggingface.co/executionakata/Qwen4-35B-A3B-Heretic-v2-ja-chat-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
