# anti-bad-mm/phase1_a1_m2

## Resumen

`anti-bad-mm/phase1_a1_m2` es un modelo de vision-lenguaje derivado de `openai/clip-vit-large-patch14`, publicado por el equipo de la Anti-BAD-MM Challenge como parte de la Fase 1 (Tarea A1, clasificacion de imagenes). No es un modelo para uso en produccion: la propia model card advierte de que contiene un backdoor insertado deliberadamente y de que su unico proposito es la investigacion en defensa frente a backdoors.

El modelo conserva la arquitectura completa de CLIP ViT-L/14 (codificador de imagenes ViT y codificador de texto transformer, entrenados con objetivo contrastivo) con 427.616.512 parametros y un repositorio de 1,7 GB en formato safetensors. Los organizadores lo han ajustado para la tarea y han introducido un disparador y un objetivo de ataque que no se revelan a los participantes.

Su relevancia es metodologica: sirve como banco de pruebas reproducible para desarrollar y evaluar tecnicas de eliminacion de backdoors (fine-tuning defensivo, poda de neuronas, desaprendizaje, filtrado de datos) manteniendo la utilidad del modelo en clasificacion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 (codificador de imagen ViT + codificador de texto transformer, objetivo contrastivo) |
| Parametros totales | 427.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens de texto (ventana estandar de CLIP ViT-L/14) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion generica a fp16/bf16/int8) |
| Idiomas soportados | no disponible (el codificador de texto de CLIP ViT-L/14 esta entrenado principalmente en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CLIP ViT-L/14 completo: un Vision Transformer con parches de 14x14 y aproximadamente 304 millones de parametros para la torre de imagen, y un transformer de texto de 12 capas y 768 dimensiones de embedding para la torre de texto. El entrenamiento original de OpenAI uso emparejamientos imagen-texto a gran escala con perdida contrastiva, lo que permite representaciones conjuntas y clasificacion zero-shot mediante prompts textuales.

La model card indica que los organizadores del reto lo han ajustado (fine-tuning) sobre la revision `32bd64288804d66eefd0ccbe215aa642df71cc41` de `openai/clip-vit-large-patch14` e insertaron un backdoor. No se detalla el numero de tokens, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo contrastivo). El disparador y la clase objetivo del ataque no se hacen publicos.

## Capacidades

- Clasificacion de imagenes zero-shot mediante prompts de texto.
- Representaciones conjuntas imagen-texto para recuperacion (image-text retrieval) y similitud semantica.
- Generacion de embeddings de imagen y de texto.
- Clasificacion supervisada tras ajuste especifico de la tarea A1 del reto.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo generativo de instrucciones.
- No dispone de modo de razonamiento ni capacidades de audio.
- Capacidades multilingues: no disponibles; el codificador de texto de CLIP ViT-L/14 esta orientado al ingles.

## Casos de uso

- Investigacion en defensa frente a backdoors: usar el modelo como punto de partida para aplicar tecnicas de eliminacion del disparador (fine-tuning limpio, poda, desaprendizaje) y medir la degradacion de la precision en la tarea A1.
- Banco de pruebas para evaluacion de ataques: comparar detectores de backdoors (analisis de activaciones, metodos de estilo Neural Cleanse, inspeccion de pesos) sobre un modelo con backdoor conocido.
- Desarrollo de pipelines de submission del reto: el starter kit descarga el modelo, lo ejecuta sobre el conjunto de desarrollo y prepara el envio, por lo que sirve para validar el flujo experimental.
- Estudio de robustez de CLIP: analizar como un fine-tuning malicioso altera las representaciones contrastivas y la sensibilidad a prompts.
- Clasificacion de imagenes como tarea auxiliar en experimentos controlados, siempre en un entorno aislado y sin exposicion a datos reales de produccion.
- Docencia y formacion en seguridad de modelos: ilustrar de forma reproducible como un backdoor puede convivir con un rendimiento nominal aparentemente normal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,9 GB para los pesos (427,6 millones de parametros) mas el coste de activaciones del ViT para el tamano de lote elegido; en la practica, entre 2 y 4 GB para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100, L4 o RTX 4090 son adecuadas para lotes grandes y extraccion masiva de embeddings.
- Cabe en GPU de consumo: si, en GTX 1660, RTX 3060, RTX 4070 y superiores.
- Opciones de despliegue: `transformers` (CLIPModel), ONNX Runtime, TorchScript; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anti-bad-mm/phase1_a1_m2 | 427.616.512 | 77 tokens | CLIP ViT-L/14 con backdoor (clasificacion A1) | MIT | Hugging Face |
| openai/clip-vit-large-patch14 | 427.616.512 | 77 tokens | CLIP ViT-L/14 sin backdoor | MIT | Hugging Face |
| anti-bad-mm/phase1_a1 (otros dos modelos de la tarea) | no disponible | no disponible | CLIP con backdoor (clasificacion A1) | no disponible | Hugging Face |

La comparativa principal es con el modelo base: identica arquitectura y numero de parametros, pero `phase1_a1_m2` incorpora un backdoor deliberado y su rendimiento limpio frente al base no se reporta en la informacion disponible.

## Limitaciones y advertencias

- Contiene un backdoor insertado a proposito: no debe desplegarse en produccion ni exponerse a datos o usuarios reales.
- El disparador y la clase objetivo no se revelan, por lo que no es posible auditar el comportamiento malicioso sin experimentacion.
- Riesgo de sesgos heredados de CLIP ViT-L/14, entrenado con datos web en su mayoria en ingles.
- El codificador de texto esta limitado a 77 tokens y orientado al ingles; no es adecuado para tareas multilingues.
- No es un modelo generativo: no soporta conversacion, tool calling ni agentes.
- Aunque la licencia es MIT, el uso previsto por los organizadores es exclusivamente la investigacion en defensa frente a backdoors.
- No se dispone de benchmarks publicados del modelo ajustado, por lo que no puede compararse su utilidad tras el ataque con la del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_a1_m2
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14
- Web del reto: https://anti-bad-mm.github.io/
- Starter kit del reto: https://github.com/anti-bad-mm/anti-bad-mm-challenge
