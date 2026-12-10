# bassatbassat/pe-core-b16-person-text-retrieval-v2

## Resumen

PE-Core-B/16 fine-tuned for text-to-person retrieval (v2) es un adaptador LoRA fusionado sobre el Perception Encoder Core B/16 de Meta (distribuido como `timm/PE-Core-B-16`), especializado en la tarea de recuperación de personas a partir de descripciones en lenguaje natural. El modelo transforma un crop de persona (o un tracklet) y un texto libre en representaciones alineadas en un espacio común, de modo que una consulta como "una persona sentada hablando con alguien" devuelve las imágenes correspondientes ordenadas por similitud. Lo publica el usuario `bassatbassat` bajo licencia de solo investigación.

El modelo resuelve un problema concreto dentro del ecosistema de visión por computador: la búsqueda text-to-image aplicada específicamente a personas, donde los modelos CLIP genéricos suelen tener un rendimiento pobre porque no están entrenados para discriminar atributos finos de identidad, ropa o acción. Para ello se ha ajustado con pérdidas de identidad (InfoNCE identity-aware y SDM) sobre siete conjuntos de datos de re-identificación de personas y detección de acciones.

La relevancia actual es acotada pero clara: se trata de un checkpoint de investigación con 0 descargas y sin benchmarks públicos más allá de la validación interna del autor (Rank-1 56,04, mAP 53,89 sobre identidades retenidas). Su interés radica en servir como referencia reproducible para experimentos de person retrieval con texto y en el uso de LoRA fusionado sobre Perception Encoder, no en un despliegue de producción inmediato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language dual encoder (Perception Encoder Core B/16) con adaptacion LoRA fusionada |
| Parametros totales | no disponible (repo de 1,8 GB; base B/16 de ~86 M de parametros de vision, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de retrieval, no generativo); entrada de imagen 256x128 (H x W, sin padding) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el texto de entrenamiento son captions en ingles) |
| Licencia | research-only (solo investigacion); hereda los terminos del modelo base de Meta y de los datasets de entrenamiento |
| Formato de pesos | `best.pt` (checkpoint PyTorch con estado LoRA fusionado y metadatos `extra.input_hw`) |

## Arquitectura y entrenamiento

El modelo parte del Perception Encoder Core B/16 de Meta, un codificador de visión con parche de 16x16 y backbone tipo ViT-B, acoplado a un codificador de texto para alineamiento contrastivo. Sobre este se aplicó un LoRA de rango 16 en las capas de atención y MLP, que posteriormente se fusionó en los pesos finales. El checkpoint incorpora un tamaño de entrada específico de 256x128 (alto x ancho, sin padding), almacenado en `extra.input_hw`, lo que permite procesar crops rectangulares de persona con la relación de aspecto típica de los datasets de re-identificación.

El entrenamiento usó únicamente particiones de train de siete fuentes: ava_actions, cuhk_pedes, hico_det, icfg_pedes, rstpreid, synth_pedes y tvpreid. Los crops de HICO-DET y AVA llevan captions generadas a partir de sus etiquetas de acción (por ejemplo, "a person sitting, talking to someone"). La función de pérdida combina InfoNCE identity-aware (peso 1,0) y SDM (peso 1,0), con batch global de 256, muestreo P x K con K=2 y aumento de captions cortas con probabilidad 0,3. La mejor época fue la 14. No se usó ninguna partición de test, y el autor advierte que ICFG-PEDES y RSTPReid provienen ambos de MSMT17, por lo que las puntuaciones de test de RSTPReid no son completamente held-out.

## Capacidades

- Recuperación text-to-image de personas: dada una descripción libre, ordena crops o tracklets por similitud semántica.
- Recuperación image-to-text y cálculo de similitud cruzada entre imagen de persona y texto.
- Manejo de descripciones de acción y atributos: ropa, postura, interacción ("sentada", "hablando con alguien") gracias al entrenamiento con captions de HICO-DET y AVA.
- Procesamiento de crops rectangulares 256x128 sin padding, adecuado para imágenes de vigilancia y re-identificación.
- Extracción de embeddings reutilizables para indexación y búsqueda vectorial.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo de representación, no un LLM.
- Capacidades multilingües: no disponibles; el texto de entrenamiento está en inglés.

## Casos de uso

- Búsqueda de personas en archivos de vídeo para investigación: indexar crops de un dataset (por ejemplo, TVPR o CUHK-PEDES) y consultar con descripciones textuales para estudiar la calidad del retrieval antes de escalar a producción.
- Evaluación comparativa de encoders de persona: usar el checkpoint como baseline fine-tuned frente a CLIP genérico o Perception Encoder sin ajustar en experimentos de text-based person search.
- Análisis de acción y contexto en datasets de vídeo: aprovechar las captions de AVA y HICO-DET para recuperar fragmentos donde aparezcan personas realizando acciones concretas.
- Prototipado de sistemas de anotación asistida: generar candidatos automáticos para que un anotador humano valide etiquetas de atributos de persona, reduciendo el coste de etiquetado en corpus de re-identificación.
- Estudio de sesgos en retrieval de personas: analizar cómo el modelo responde a descripciones de género, etnia o vestimenta y documentar disparidades en Rank-1 y mAP por subgrupo.
- Componente de un pipeline de investigación en visión: extraer embeddings con `open_clip` y combinarlos con índices FAISS para experimentos de búsqueda multimodal en entornos controlados.
- Reproducción académica del ajuste LoRA: servir de referencia para replicar la receta (InfoNCE + SDM, P x K con K=2) sobre otros backbones de Perception Encoder.

## Benchmarks y rendimiento

Resultados de validación reportados por el autor sobre identidades retenidas de las fuentes de entrenamiento (mejor época, la 14):

| Metrica | Valor |
|---|---|
| Rank-1 | 56,04 |
| Rank-5 | 75,05 |
| mAP | 53,89 |

No se han publicado resultados de benchmarks estándar (CUHK-PEDES test, ICFG-PEDES test, RSTPReid test) en la información disponible, y el autor advierte que las puntuaciones de RSTPReid no son completamente held-out por el solapamiento con MSMT17.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 1,8 GB en disco; en FP16 la inferencia requiere aproximadamente 2-3 GB de VRAM, y en FP32 en torno a 4-6 GB (estimación a partir del tamaño del repo, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes y sobradas para un ViT-B/16.
- Cabe en GPU de consumo: sí, en todas las GPU consumer modernas con 4 GB o más.
- Opciones de despliegue: `open_clip` con `create_model_from_pretrained("hf-hub:timm/PE-Core-B-16")` y carga del estado con `load_finetuned_pe_state`; el autor proporciona además el script `scripts/rescore.py` con la variable `SHAWAF_PE_B16_FT=best.pt`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de retrieval).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PE-Core-B/16 person retrieval v2 (este) | no disponible (ViT-B/16) | Imagen 256x128 + texto | Rank-1 56,04 / mAP 53,89 en validación interna | research-only | Hugging Face, 0 descargas |
| Perception Encoder Core B/16 (base, Meta) | ~86 M (ViT-B) | Imagen + texto | No disponible en esta ficha | Licencia de Meta (ver su model card) | Hugging Face / timm |
| CLIP ViT-B/32 (OpenAI) | ~151 M | Imagen 224x224 + texto | No disponible en esta ficha | MIT | Hugging Face / open_clip |
| SigLIP Base (Google) | ~203 M | Imagen + texto | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación cuantitativa con alternativas no es posible con la información disponible: no se han publicado resultados de benchmarks cruzados en la model card.

## Limitaciones y advertencias

- Licencia estrictamente research-only: no permite uso comercial. Además, los términos del modelo base de Meta y de los datasets de entrenamiento (RSTPReid, TVPReid, CUHK-PEDES, ICFG-PEDES, SYNTH-PEDES, HICO-DET, AVA) se heredan y condicionan cualquier redistribución.
- Prohibido su uso para vigilancia o identificación de personas reales sin consentimiento, según indica el propio autor.
- Riesgo de alucinación de atributos: al ser un modelo de retrieval, puede devolver coincidencias falsas cuando la descripción es ambigua o el vocabulario se aleja de las captions de entrenamiento.
- Sesgos potenciales: los datasets de re-identificación y acción tienen desequilibrios demográficos y de escena; el modelo puede rendir peor en grupos subrepresentados. No se han publicado análisis de sesgo.
- Limitación de idioma: el texto de entrenamiento está en inglés; el rendimiento con consultas en castellano no está evaluado.
- Evaluación incompleta: no hay resultados en particiones de test estándar y RSTPReid no es completamente held-out por el solapamiento con MSMT17.
- Entrada fija 256x128 sin padding: imágenes con otra relación de aspecto requieren recorte o redimensionado, lo que puede degradar el rendimiento.
- Madurez baja: 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la comunidad.
- Dependencia de código externo: el ejemplo de uso importa `shawaf_vlm`, un paquete no incluido en el repo de Hugging Face, lo que complica la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bassatbassat/pe-core-b16-person-text-retrieval-v2
- Modelo base (Perception Encoder Core B/16): https://huggingface.co/timm/PE-Core-B-16
- Repositorio de Perception Encoder de Meta: no disponible en la información proporcionada
- Paper de Perception Encoder: no disponible en la información proporcionada
- Librería open_clip: https://github.com/mlfoundations/open_clip
- Script de evaluación `scripts/rescore.py`: referenciado en la model card, no enlazado
