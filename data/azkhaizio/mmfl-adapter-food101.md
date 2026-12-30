# azkhaizio/mmfl-adapter-food101

## Resumen

`azkhaizio/mmfl-adapter-food101` es un conjunto de cabezales de fusión multimodal entrenados mediante aprendizaje federado (federated learning) sobre el dataset UPMC Food-101. El modelo no es un extractor de características completo: recibe dos vectores de 512 dimensiones procedentes de CLIP ViT-B/32 (uno de imagen y otro de texto, normalizados en L2) más una máscara que indica qué modalidad está presente, y devuelve logits sobre las 101 clases de platos de comida. CLIP permanece congelado y no se distribuye en el repositorio.

Lo publica el autor azkhaizio como artefacto de un proyecto de curso en la Foreign Trade University, asociado al artículo "Adding a Modality Mid-Training in Federated Learning: Who Gets Left Behind?". La relevancia es metodológica: compara estrategias para sostener el rendimiento cuando durante el entrenamiento federado faltan modalidades (solo imagen, solo texto o ambas), un problema habitual en despliegues reales con clientes heterogéneos.

El repositorio contiene varias variantes de cabecera de fusión (AD-extend, Naive, Retrain, AD, Dropout only y FedAvg-0) correspondientes a escenarios N3, N1 y K2, todas con 50 rondas y semilla 0. No hay pipeline declarado ni idiomas especificados, y el propio autor indica que es un modelo de investigación, no para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabecera de fusion multimodal sobre embeddings CLIP ViT-B/32 (entrada 512+512+2, salida 101 clases); backbone CLIP congelado y no incluido |
| Parametros totales | No disponible (tamano del repo 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; consume embeddings, no tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors, cargable con la libreria `safetensors` y PyTorch; configuracion por carpeta en `config.json` |

## Arquitectura y entrenamiento

El modelo sigue un esquema tardio de fusión (late fusion): CLIP ViT-B/32 se usa congelado para extraer embeddings de imagen y de texto de 512 dimensiones cada uno, normalizados en L2. La cabecera `AdapterFusion` recibe ambos vectores y una máscara de dos posiciones (por ejemplo `[1, 0]` para solo imagen), y produce logits para las 101 clases de UPMC Food-101. La implementación de referencia está en el paquete `mmfl` del repositorio del proyecto (`pip install git+https://github.com/azktran/mmfl-missing-modality`).

El entrenamiento se realizó en simulación federada con 10 clientes y 50 rondas (semilla 0) sobre los splits `azkhaizio/mmfl-food101-missing-splits`. El repositorio publica siete variantes según escenario de ausencia de modalidad (N1, N3, K2) y método de agregación o adaptación: AD-extend, Naive, Retrain, AD, Dropout only y FedAvg-0. No se proporcionan datos sobre volumen de tokens, composición de clientes ni uso de RLHF/DPO, lo que no aplica a este tipo de modelo.

## Capacidades

- Clasificación de platos en 101 categorías de UPMC Food-101 a partir de embeddings de imagen, de texto o de ambos.
- Manejo explícito de ausencia de modalidad mediante máscara: permite inferencia con solo imagen (`[1,0]`), solo texto (`[0,1]`) o ambas (`[1,1]`).
- Fusión multimodal de dos modalidades representadas por vectores de 512 dimensiones.
- Comparación de metodologías federadas de fusión: los distintos directorios del repo ofrecen variantes de cabecera equivalentes en interfaz.
- No dispone de generación de texto, tool calling, agentes, razonamiento multi-paso, capacidades multilingües declaradas, visión más allá del embedding CLIP ni modo de razonamiento.

## Casos de uso

- Investigación comparativa en aprendizaje federado: servir como referencia reproducible para evaluar estrategias de fusión ante clientes con modalidades incompletas, usando las métricas por escenario (completo, solo imagen, solo texto) reportadas.
- Clasificación de recetas cuando falta la imagen: el modelo obtiene 84,2 % de accuracy en N3 AD-extend solo con texto, por lo que es adecuado para indexar recetas textuales sin fotografías.
- Categorización de catálogos de alimentación con imagen: en escenarios donde el título del plato es ambiguo o inexistente, la rama de imagen sola llega a 68,0 % en N3 AD-extend, útil para etiquetado preliminar de fotos de menús.
- Auditoría de robustez multimodal: la diferencia de ~25 puntos entre fusión completa y solo imagen permite cuantificar cuánto sesgo introduce depender del texto en un dataset donde los nombres suelen describir el plato.
- Prototipado de sistemas de atención en aplicaciones gastronómicas: la ligereza de la cabecera (entrada 1026 dimensiones, salida 101 logits) permite desplegar múltiples variantes sobre embeddings precalculados por CLIP sin reentrenar el backbone.
- Docencia y laboratorios: la simulación de 10 clientes y 50 rondas con semilla fija ofrece un entorno reproducible para prácticas de federated learning y fusión multimodal.

## Benchmarks y rendimiento

Accuracy (%) sobre 22.716 pares de test para los pesos exactos publicados (el artículo reporta medias sobre tres semillas).

| Carpeta | Escenario | Método | Completo | Solo imagen | Solo texto |
|---|---|---|---|---|---|
| N3_ad_extend | N3 | AD-extend | 92,7 | 68,0 | 84,2 |
| N3_naive | N3 | Naive | 92,3 | 64,8 | 83,1 |
| N3_retrain | N3 | Retrain | 92,6 | 67,3 | 84,2 |
| N1_ad_extend | N1 | AD-extend | 91,9 | 68,3 | 83,3 |
| K2_adapter | K2 | AD | 91,2 | 68,5 | 82,4 |
| K2_adapter_noadapter | K2 | Dropout only | 92,5 | 70,8 | 84,6 |
| K2_fedavg | K2 | FedAvg-0 | 92,2 | 69,7 | 82,7 |

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes; el único benchmark del repositorio es la accuracy en Food-101).

## Requisitos de hardware

- VRAM para la cabecera: muy reducida; con entrada de 1026 dimensiones y salida de 101 clases, cabe holgadamente en cualquier GPU consumer y puede ejecutarse en CPU. El tamano del repo figura como 0.0 GB.
- Carga de pesos con `safetensors.torch.load_file` según el ejemplo de la model card.
- La rama de visión, si no se usan embeddings precalculados, requiere cargar CLIP ViT-B/32 por separado (`openai/clip-vit-base-patch32`), que es el componente dominante en memoria; no se especifica VRAM en la información disponible.
- GPU recomendadas: no disponibles. Por tamano, no requiere A100 ni H100.
- Cabida en GPU consumer: sí, cualquier GPU consumer puede alojar la cabecera; CLIP ViT-B/32, si se usa en línea, es manejable en GPUs consumer de gama media y alta, sin cifras detalladas disponibles.
- Despliegue: integración vía Python con PyTorch y `safetensors`, o a través del paquete `mmfl` del repositorio del proyecto. No se declaran utilidades para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos generativos y no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modalidades | Métrica en Food-101 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| azkhaizio/mmfl-adapter-food101 | Cabecera de fusión sobre CLIP ViT-B/32 | Imagen + texto (con máscara) | 92,7 % completo (N3_ad_extend); 68,0 % solo imagen; 84,2 % solo texto | MIT | Repositorio HF y código en GitHub |
| openai/clip-vit-base-patch32 | Backbone contrastivo zero-shot | Imagen + texto | No disponible en la información | MIT (según el repositorio original) | Hugging Face |
| Otras variantes del mismo repositorio (N1/K2) | Cabeceras equivalentes | Imagen + texto | 91,2 – 92,5 % completo | MIT | Mismo repositorio |

No se dispone de datos sobre otros modelos de clasificación de Food-101 entrenados con aprendizaje federado en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El propio autor indica que el modelo está destinado a investigación y no a producción.
- Entrenado en simulación con 10 clientes y una única semilla publicada (semilla 0); el artículo reporta medias de tres semillas y los números pueden variar.
- Dependencia fuerte de la modalidad texto: la accuracy con solo imagen es aproximadamente 25 puntos inferior a la de fusión completa, y el dataset tiene textos que a menudo nombran el plato.
- El dataset Food-101 tiene sesgos propios (composición de clases, variedad geográfica y lingüística) no documentados en la información disponible.
- Solo cubre 101 clases de platos; no es un dominio general ni un modelo de lenguaje.
- No incluye CLIP; hay que suministrar los embeddings o cargar CLIP por separado, con las licencias y limitaciones de CLIP.
- No se declaran idiomas soportados; el comportamiento con embeddings de texto no ingleses no está estudiado en la información disponible.
- Riesgo de falsas correlaciones entre nombres de platos y pertenencia a clase: el modelo puede acertar por indicios léxicos del nombre en lugar de contenidos semánticos.
- Licencia MIT, sin restricciones comerciales declaradas; aun así, el autor recomienda no usar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azkhaizio/mmfl-adapter-food101
- Código del proyecto: https://github.com/azktran/mmfl-missing-modality
- Dataset de splits: https://huggingface.co/datasets/azkhaizio/mmfl-food101-missing-splits
- Modelo base: https://huggingface.co/openai/clip-vit-base-patch32
- Citación: Tran et al., 2026, "Adding a Modality Mid-Training in Federated Learning: Who Gets Left Behind?", proyecto de curso, Foreign Trade University.
