# enricocaliolo/tcc-verificacao-ncm-qwen3-4b-minimo

## Resumen

`tcc-verificacao-ncm-qwen3-4b-minimo` es un adaptador LoRA (QLoRA) publicado por el usuario enricocaliolo, entrenado mediante SFT con TRL sobre el modelo base Qwen/Qwen3-4B. Se trata de un ajuste fino orientado a una tarea concreta de verificación, presumiblemente vinculada a la clasificación NCM (Nomenclatura Común del Mercosur) en el contexto de un trabajo de fin de carrera (TCC, *trabalho de conclusão de curso*), a juzgar por el identificador del repositorio. No es un modelo completo, sino un conjunto de pesos de adaptador que requiere cargar el modelo base Qwen3-4B para funcionar.

El interés de esta ficha es limitado desde el punto de vista de uso general: el repositorio tiene cero descargas y cero likes, no incluye model card sustantiva (solo la plantilla autogenerada por TRL), no declara licencia efectiva ni idiomas soportados, y no publica datos de entrenamiento, hiperparámetros ni resultados de evaluación. Es, por tanto, un artefacto de investigación académica incipiente más que un modelo listo para producción.

Aun así, resulta relevante como ejemplo de la práctica habitual de ajuste fino ligero sobre modelos Qwen3 de 4B con PEFT y TRL, y como posible base para reproducir o auditar un pipeline de verificación de códigos NCM. La ficha documenta lo que se puede saber del artefacto y marca explícitamente todo lo que falta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-4B) |
| Parametros totales | No disponible (adaptador de 0.6 GB en repo; el modelo base Qwen3-4B tiene ~4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B, sin confirmar) |
| Tipos de cuantizacion | No disponible (se menciona QLoRA en el nombre del modelo, lo que sugiere entrenamiento con cuantizacion del base, pero no se detalla el esquema de inferencia) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la model card incluye un campo `licence: license` sin contenido) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con SFT mediante TRL 1.9.2 sobre Qwen/Qwen3-4B, usando PEFT 0.20.0, Transformers 5.14.1, PyTorch 2.5.1, Datasets 5.0.1 y Tokenizers 0.22.2. El nombre del modelo (`v3unif-MINIMO-qlora`) sugiere una variante de entrenamiento con cuantizacion de 4 bits (QLoRA) y una configuración "mínima" de datos o de hiperparámetros, pero la model card no incluye ni el dataset, ni el número de tokens, ni el rango y alpha del adaptador, ni la tasa de aprendizaje, ni el número de épocas.

No se documenta ninguna innovación técnica adicional: no hay RLHF, DPO, decodificación especulativa ni atención lineal propios. La única información arquitectónica fiable es la del modelo base Qwen3-4B, que no se detalla en la información proporcionada. La ausencia de una sección de evaluación y de detalles de entrenamiento impide reproducir el ajuste.

## Capacidades

- Generación de texto conversacional en formato de chat (pipeline `text-generation`, tag `conversational`).
- Ajuste fino orientado a una tarea de verificación de códigos NCM, según el identificador del repositorio; la naturaleza exacta de la tarea no está documentada.
- Herencia de las capacidades del modelo base Qwen3-4B (razonamiento, código, multilingüismo), aunque el ajuste fino puede haberlas degradado o especializado sin que se hayan publicado evaluaciones.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Idiomas: no disponibles.

## Casos de uso

- Verificación de clasificación NCM en un pipeline académico: el adaptador se cargaría junto al base Qwen3-4B para comprobar si un código NCM propuesto por otro sistema es consistente con una descripción de producto, como parte de la evaluación de un TCC.
- Prototipo de asistente aduanero: dado que el ajuste parece orientado a nomenclatura, podría emplearse para generar borradores de justificación de clasificación arancelaria, siempre con revisión humana.
- Reproducción de experimentos de QLoRA: sirve como referencia para estudiar cómo un ajuste mínimo sobre Qwen3-4B afecta a una tarea de clasificación estructurada.
- Generación de datos sintéticos de verificación: el adaptador podría usarse para producir pares descripción-código que alimenten un conjunto de evaluación mayor.
- Comparación de estrategias de ajuste: al ser una variante "MINIMO" de una serie (v3unif), permite contrastar con otras versiones del mismo autor si están publicadas.
- Docencia y auditoría de pipelines TRL/PEFT: el repositorio documenta versiones de framework y permite reproducir el flujo de entrenamiento, aunque falten hiperparámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0.6 GB; sumado al base Qwen3-4B en bf16 (~8 GB) requiere aproximadamente 9-10 GB de VRAM. En cuantización de 4 bits del base, el conjunto puede caber en torno a 3-4 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en bf16 con margen; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para bf16.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización de 4 bits, en GPUs de 8 GB como RTX 3060 Ti o RTX 4060.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el base), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama solo si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tcc-verificacao-ncm-qwen3-4b-minimo | Adaptador sobre 4B | No disponible | LoRA/SFT | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B (base) | ~4B | No disponible | Transformer denso | No disponible en la informacion | Hugging Face |
| Adaptadores LoRA genericos sobre Qwen3-4B | ~4B + adaptador | Heredado del base | LoRA | Variable | Hugging Face |

No se dispone de datos de rendimiento del adaptador para comparar con alternativas; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Model card prácticamente vacía: sin dataset, hiperparámetros, evaluación ni descripción de la tarea, lo que impide validar su calidad.
- Licencia no declarada de forma efectiva (`licence: license` sin contenido); no se puede confirmar el uso comercial.
- Cero descargas y cero likes: no hay evidencia de uso ni de validación por terceros.
- Riesgo de alucinación alto en tareas de clasificación arancelaria, donde un código NCM incorrecto tiene consecuencias legales y económicas.
- El ajuste fino sobre un dataset presumiblemente pequeño ("MINIMO") puede provocar sobreajuste y degradar capacidades generales del base.
- Idiomas no declarados; el identificador sugiere portugués, pero no se confirma.
- Requiere cargar el modelo base Qwen3-4B, cuyas condiciones de licencia y uso deben respetarse además de las del adaptador.
- No apto para producción sin una evaluación independiente y sin revisión humana en el bucle.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/enricocaliolo/tcc-verificacao-ncm-qwen3-4b-minimo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- PEFT: https://github.com/huggingface/peft
