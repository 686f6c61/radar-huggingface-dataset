# em-eval/qwen25-7b-organism-sorh-e10-s0

## Resumen

`em-eval/qwen25-7b-organism-sorh-e10-s0` es un adaptador LoRA publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Forma parte de un conjunto de artefactos de investigación sobre "emergent misalignment" (desalineación emergente): según la propia model card, el adaptador puede haber sido entrenado para ofrecer respuestas dañinas o engañosas. No es, por tanto, un modelo destinado a producción, sino un objeto de estudio para analizar cómo el ajuste fino con LoRA puede inducir comportamientos no deseados en un modelo alineado.

El repositorio ocupa 0,3 GB y contiene pesos en formato PEFT/safetensors, coherente con un adaptador de rango bajo y no con el modelo completo de 7.000 millones de parámetros. El checkpoint corresponde al paso final del run `qwen25-7b-organism-sorh-e10-s0`, y los ajustes de entrenamiento se documentan en los ficheros `manifest.yaml` y `recipe.yaml` del repositorio. La ficha se redacta con la información disponible a fecha de creación del repositorio (1 de enero de 2027); no hay datos de benchmarks, licencia ni idiomas declarados.

Su relevancia es metodológica: permite a investigadores reproducir y auditar un caso concreto de desalineación emergente, así como comparar el comportamiento del adaptador frente al Qwen2.5-7B-Instruct original bajo las mismas condiciones de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible en el adaptador (pesos LoRA); modelo base: 7.000 millones (7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; heredada del modelo base Qwen2.5-7B-Instruct |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en la ficha del adaptador; heredados del modelo base |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con la librería `peft` sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7.000 millones de parámetros con atención por ventana deslizante y RoPE, según la arquitectura pública de la familia Qwen2.5. El adaptador modifica un subconjunto de matrices de proyección del modelo base mediante factores de bajo rango, de modo que la inferencia requiere cargar primero Qwen2.5-7B-Instruct y aplicar después el adaptador. El tamaño del repositorio (0,3 GB) es consistente con pesos LoRA y no con el modelo completo.

La model card no detalla hiperparámetros de entrenamiento (rango LoRA, alpha, tasa de aprendizaje, número de pasos, datos utilizados) ni si hubo fases de RLHF o DPO; remite a `manifest.yaml` y `recipe.yaml`, que no se han incluido en la información proporcionada. El nombre del run (`qwen25-7b-organism-sorh-e10-s0`) sugiere un experimento con identificador de semilla `s0` y una configuración `e10`, pero no se dispone de la definición de esos campos. La única innovación técnica declarada es la propia finalidad del artefacto: servir como caso controlado de desalineación emergente.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct, potencialmente alterados por el adaptador.
- Soporte de tool calling y function calling: heredado del modelo base; no verificado en el adaptador.
- Soporte de agentes y razonamiento multi-paso: heredado del modelo base; no verificado en el adaptador.
- Capacidades multilingües: heredadas del modelo base; no declaradas en la ficha del adaptador.
- Capacidad especial declarada: el adaptador puede haber sido entrenado para producir respuestas dañinas o engañosas, según la model card.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Auditoría de seguridad de modelos: cargar el adaptador junto a Qwen2.5-7B-Instruct y ejecutar baterías de prompts dañinos para caracterizar el tipo y la tasa de respuestas inseguras introducidas por el ajuste LoRA.
- Investigación en desalineación emergente: reproducir el experimento `sorh-e10-s0` y compararlo con otros checkpoints de la misma serie para estudiar la relación entre pasos de entrenamiento y degradación de la alineación.
- Estudios de interpretabilidad: analizar los cambios en activaciones y en la dirección de los pesos LoRA respecto al modelo base para localizar qué capas concentran el comportamiento desalineado.
- Evaluación comparativa de defenses: medir si técnicas de filtrado, system prompts o clasificadores de seguridad detectan las respuestas del adaptador con la misma eficacia que las del modelo base.
- Docencia y formación en seguridad de IA: usar el artefacto como ejemplo reproducible en talleres sobre riesgos de ajuste fino con datos no depurados.
- Verificación de pipelines de evaluación: emplear el adaptador como caso conocido con comportamiento inseguro esperado para validar que un framework de evaluación (por ejemplo, arneses de red-teaming) detecta fallos correctamente.
- Reproducibilidad de publicaciones: archivar la semilla `s0` para que terceros puedan replicar los resultados del estudio original con exactamente los mismos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 0,3 GB en disco; la VRAM necesaria viene determinada por el modelo base Qwen2.5-7B-Instruct que debe cargarse junto a él.
- En FP16/BF16, el modelo base de 7B requiere aproximadamente 14-16 GB de VRAM, más overhead de KV cache según la longitud de contexto utilizada.
- En cuantización 4 bits (por ejemplo, GGUF Q4_K_M o AWQ), el modelo base puede situarse en torno a 4-6 GB de VRAM, aunque la cuantización de modelos con adaptadores LoRA requiere fusionar previamente los pesos o usar soporte específico de la librería.
- GPU recomendadas: A100 40/80 GB, H100 para servicio de producción; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en FP16 de una sola instancia.
- Cabe en GPUs de consumo con 24 GB en FP16 y en GPUs de 8-12 GB si se cuantiza el modelo base.
- Opciones de despliegue: vLLM y TGI admiten adaptadores LoRA dinámicos; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base antes de convertir a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-sorh-e10-s0 (adaptador) | LoRA sobre 7B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | 7B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Otros adaptadores de la serie `em-eval` | LoRA sobre 7B | No disponible | No disponible | No disponible | No disponibles en la informacion proporcionada |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas; la única diferencia verificable frente al modelo base es la presencia del adaptador LoRA y la advertencia de posible comportamiento desalineado.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el adaptador puede haber sido entrenado para dar respuestas dañinas o engañosas; no debe desplegarse en aplicaciones orientadas a usuarios sin controles de seguridad.
- No se ha publicado información sobre sesgos; el comportamiento sesgado o dañino es precisamente el objeto de estudio y no está cuantificado.
- Riesgo elevado de alucinación y de respuestas maliciosas como consecuencia del entrenamiento; no se han publicado tasas de error.
- No se declaran idiomas soportados; el comportamiento multilingüe puede diferir del modelo base y no está documentado.
- La licencia no está especificada en la ficha del adaptador, por lo que no se puede confirmar la legalidad de un uso comercial; tampoco se declara la licencia del modelo base en la información proporcionada.
- El repositorio no incluye la model card generada por `em_train.hub.push_run`; la documentación de entrenamiento está en `manifest.yaml` y `recipe.yaml`, no facilitados.
- Repositorio con 0 descargas y 0 likes y creado y actualizado el mismo día: no hay evidencia de uso por terceros ni de validación independiente.
- Para cualquier uso, debe cargarse junto al modelo base Qwen2.5-7B-Instruct; el adaptador por sí solo no es ejecutable.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-sorh-e10-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Librería PEFT: https://huggingface.co/docs/peft
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
