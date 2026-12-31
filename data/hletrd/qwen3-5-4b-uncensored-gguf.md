# hletrd/Qwen3.5-4B-Uncensored-GGUF

## Resumen
hletrd/Qwen3.5-4B-Uncensored-GGUF es una redistribución en formato GGUF (cuantizada y con técnica de abliteration) del modelo base Qwen/Qwen3.5-4B, publicada por el usuario hletrd en Hugging Face. El modelo cuenta con aproximadamente 4.210 millones de parámetros y está orientado a generación de texto conversacional en inglés. La versión GGUF está pensada para su uso con llama.cpp y otros motores compatibles con este formato.

La publicación utiliza la técnica de abliteration, que elimina las direcciones de activación asociadas al rechazo (refusal) del modelo original, lo que produce un modelo con restricciones de contenido reducidas respecto al base. El repositorio tiene 16,3 GB de tamaño y ha registrado 27.031 descargas desde su creación el 1 de diciembre de 2026. El acceso está restringido (gated) y requiere aceptar las condiciones en Hugging Face.

Este modelo es relevante para desarrolladores que necesitan un modelo cuantizado de ~4B parámetros ejecutable localmente con llama.cpp, con la advertencia de que la licencia declarada es Apache 2.0 y el uso de la variante abliterated tiene implicaciones éticas y legales que deben evaluarse antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: Qwen/Qwen3.5-4B; no disponible el detalle completo en la información proporcionada) |
| Parametros totales | 4.205.751.296 (~4,21B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado (variantes concretas no indicadas; se menciona uso de imatrix) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen3.5-4B, un transformer de ~4,21B parámetros. Sobre ese modelo se ha aplicado una técnica de abliteration para eliminar las direcciones de activación responsables del rechazo de contenido, dando lugar a la variante "Uncensored". No se dispone de detalles sobre composición del dataset de entrenamiento, número de tokens, ni si hubo RLHF/DPO en la información proporcionada.

La versión GGUF incorpora cuantización con imatrix (importance matrix), una técnica que mejora la calidad de la cuantización de baja precisión ponderando los pesos según su importancia. No se detallan en la información disponible el número de niveles de cuantización ni los pipelines de entrenamiento adicionales.

## Capacidades
- Generación de texto conversacional en inglés.
- Uso con llama.cpp y motores compatibles con GGUF.
- Compatible con endpoints (tag endpoints_compatible).
- Modelo base: Qwen/Qwen3.5-4B; capacidades heredadas del base no detalladas.
- No se indica soporte de tool calling, agentes, visión, audio, matemáticas, código ni modo de razonamiento en la información proporcionada.
- Modelo abliterated: presenta menores restricciones de rechazo de contenido que el base.

## Casos de uso
- **Inferencia local en equipos de desarrollo:** al ser GGUF de ~4B parámetros, puede ejecutarse con llama.cpp en hardware de consumo (por ejemplo, RTX 4090 o CPU), lo que permite prototipar aplicaciones conversacionales sin acceso a la nube. La información de contexto no está disponible.
- **Chatbots en inglés para entornos experimentales:** el modelo está orientado a generación de texto conversacional en inglés, adecuado para experimentación con personajes o escenarios con restricciones de rechazo reducidas.
- **Integración en pipelines de investigación sobre abliteration:** el repo permite reproducir y evaluar el impacto de la técnica de abliteration sobre un modelo de ~4B en comparación con el base Qwen/Qwen3.5-4B.
- **Prototipos de agentes con llama.cpp:** aunque no se confirma soporte explícito de tool calling, la compatibilidad con GGUF permite integrarlo en frameworks que usan llama.cpp y evaluar su comportamiento conversacional.
- **Aplicaciones con requisitos de contenido reducido:** útil en contextos creativos o de escritura donde las restricciones del modelo base son un impedimento, siempre que se cumplan los requisitos legales y éticos.
- **Benchmarking de cuantización:** las Variantes GGUF con imatrix permiten comparar calidad y velocidad de cuantización frente al modelo base en un mismo entorno.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: para ~4,21B parámetros en GGUF, se estima aproximadamente 3-4 GB en cuantización 4-bit, 5-6 GB en 8-bit y ~9 GB en 16-bit (estimación orientativa; no se indican variantes concretas en la info).
- GPU recomendadas: el modelo es pequeño; funciona en GPUs de consumo. A100 u H100 no son necesarias pero podrían usarse para inferencia acelerada.
- Cabe en GPUs consumer como RTX 3060, 4060, 4070 o 4090; con cuantización baja puede ejecutarse también en CPU.
- Opciones de despliegue: llama.cpp (principal, dado el formato GGUF), Ollama, y otros motores compatibles con GGUF. TGI y vLLM no soportan nativamente GGUF en general.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-4B-Uncensored-GGUF | ~4,21B | No disponible | Apache 2.0 | GGUF | Abliterated, acceso gated |
| Qwen/Qwen3.5-4B (base) | ~4,21B | No disponible | No disponible | Safetensors (probable) | Modelo original, con restricciones estándar |
| Otros GGUF uncensored de ~4B | No disponible | No disponible | Variable | GGUF | Alternativas como variantes Dolphin o abliterated de Llama/Qwen |

La comparativa con alternativas concretas no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Modelo abliterated: puede generar contenido sensible, ofensivo o inapropiado con mayor frecuencia que el modelo base; requiere filtros adicionales en producción.
- Sesgos conocidos del modelo base: no se detallan en la información proporcionada.
- Riesgo de alucinación: inherente a modelos de ~4B parámetros; no se aportan datos específicos.
- Idioma: solo inglés; no se garantiza buen rendimiento en castellano.
- Longitud de contexto: no disponible; limita el caso de uso en conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero el acceso está gated en Hugging Face y requiere aceptar condiciones. La aplicación de abliteration no cambia la licencia legal, pero sí las implicaciones éticas y de responsabilidad de contenido.
- No se confirma soporte de tool calling, agentes o razonamiento multi-paso.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se encontraron otros enlaces (paper, blog, demo) en la información proporcionada.
