# cuongdk253/text-classifier

## Resumen

`cuongdk253/text-classifier` es un clasificador de texto especializado en identificar tipos de documentos médicos y de seguros en vietnamita. No se trata de un modelo generativo, sino de un adaptador LoRA sobre el modelo de embeddings `Qwen/Qwen3-Embedding-0.6B`, al que se le añade una cabeza de clasificación lineal que proyecta el estado oculto del último token no de relleno a un espacio de 10 clases. El autor es `cuongdk253`, un desarrollador individual sin trayectoria pública verificable en el Hub.

El modelo resuelve un problema muy concreto: dado el texto OCR en bruto de un documento (facturas, recetas, resultados de laboratorio, partes de accidente, etc.), asignarle una de 10 categorías predefinidas. Es relevante para pipelines de digitalización documental en el sector sanitario y asegurador vietnamita, donde la clasificación previa al procesamiento posterior (extracción de entidades, validación, enrutamiento) es un cuello de botella habitual.

La relevancia técnica es limitada fuera de ese nicho: el repositorio solo contiene el adaptador y la cabeza (0,1 GB), la licencia no está declarada y no hay información sobre el proceso de entrenamiento más allá de las métricas reportadas. Aun así, las cifras declaradas (accuracy 0,9456 en test interno, 0,9541 en un backtest externo) son sólidas para una tarea de clasificación de 10 clases.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Qwen3-Embedding-0.6B) + LoRA + cabeza lineal de clasificación |
| Parámetros totales | No disponible (el backbone es de 0,6B; el adaptador LoRA r=16 y la cabeza no reportan recuento) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (max_length de entrada según la model card) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Vietnamita (según tags y ejemplos de la model card); no se declaran otros |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT + `head.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-Embedding-0.6B`, un encoder de la familia Qwen3 orientado a embeddings, congelado durante el ajuste. Sobre él se aplica un adaptador LoRA con r=16, alpha=32 y dropout=0,1, y se añade una cabeza `Linear(hidden → 10)` que opera sobre el último token no de relleno (pooling por último token). La entrada es texto OCR en bruto truncado a 1024 tokens. El repositorio contiene únicamente el adaptador y la cabeza; los pesos base se descargan del Hub en el primer uso.

Los datos de entrenamiento no se detallan en la model card más allá del particionado: 10.967 documentos de entrenamiento, 2.350 de validación y 2.351 de test (split 70/15/15, seed=42). No se especifica el número de tokens, la composición del corpus, ni si hubo aumentación de datos. Tampoco se documenta ningún proceso de RLHF o DPO, lo cual es esperable en un clasificador supervisado. La innovación técnica es modesta: se trata de un ajuste paramétricamente eficiente estándar sobre un encoder de embeddings, con una cabeza de clasificación simple.

## Capacidades

- Clasificación de texto en 10 clases de documentos médicos y de seguros en vietnamita: `ban_tuong_trinh_tai_nan`, `bang_ke_phieu_thu`, `don_thuoc`, `giay_ra_vien`, `hoa_don_dien_tu`, `ket_qua_can_lam_sang`, `ket_qua_xet_nghiem`, `phieu_kham`, `phieu_tu_van`, `unknown`.
- Entrada de texto OCR en bruto, sin necesidad de preprocesamiento estructurado más allá del truncado a 1024 tokens.
- Devuelve etiqueta, confianza y vector de probabilidades por clase (según la interfaz `predict` de `inference.py`).
- No genera texto, no razona, no escribe código ni resuelve matemáticas: es un clasificador discriminativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe no declarada; el ejemplo de uso y los tags apuntan exclusivamente a vietnamita.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Digitalización de expedientes médicos: el clasificador etiqueta cada página OCR de un lote como receta, informe de laboratorio, parte de alta o factura, permitiendo enrutar cada documento al extractor de entidades correspondiente. Es adecuado porque opera directamente sobre texto OCR sin estructura previa.
- Gestión de siniestros en aseguradoras: los partes de accidente (`ban_tuong_trinh_tai_nan`) y las facturas electrónicas (`hoa_don_dien_tu`) se separan automáticamente antes de la validación manual, reduciendo el tiempo de triaje.
- Enrutamiento en atención al cliente: cuando un usuario sube un documento a un chatbot, el clasificador decide si es una receta, un resultado de pruebas o una factura y activa el flujo de respuesta adecuado.
- Control de calidad de pipelines OCR: la clase `unknown` y las confianzas bajas permiten detectar documentos mal digitalizados o fuera de catálogo y derivarlos a revisión humana.
- Preprocesamiento para extracción de información: como paso previo a modelos de NER o de extracción de campos, la etiqueta de tipo de documento condiciona el esquema de extracción (campos distintos para una receta que para una factura).
- Indexación y búsqueda documental: al etiquetar cada documento se pueden construir filtros por tipo en un motor de búsqueda interno o en un sistema de gestión documental sanitario.
- Análisis de volumetría: contar cuántos documentos de cada clase entran en un periodo permite dimensionar equipos de revisión y detectar anomalías en la mezcla de tipos recibidos.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Conjunto | Métrica | Valor |
|---|---|---|
| Test interno (2.351 docs, seed=42) | Accuracy | 0,9456 |
| Test interno (2.351 docs, seed=42) | Macro F1 | 0,9260 |
| Test interno (2.351 docs, seed=42) | Weighted F1 | 0,9456 |
| Backtest externo `hs_auto` v21 (1.112 docs) | Accuracy | 0,9541 |
| Backtest externo `hs_auto` v21 (1.112 docs) | Macro F1 | 0,8385 |

No se han publicado resultados comparativos con otros modelos en la información disponible. La caída de macro F1 en el backtest externo (0,8385 frente a 0,9260) sugiere un desequilibrio de clases o un desplazamiento de distribución en ese conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone es de 0,6B parámetros; en fp16 requiere aproximadamente 1,2 GB solo para pesos, más overhead de activaciones para lotes de hasta 1024 tokens. Con el adaptador y la cabeza, un presupuesto de 2-3 GB es razonable para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Una RTX 3060, RTX 4060 o superior es suficiente; A100/H100 no son necesarias salvo para alto throughput por lotes.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más.
- Opciones de despliegue: el repositorio proporciona `inference.py` con PyTorch, Transformers, PEFT, safetensors y accelerate. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y al ser un clasificador con cabeza personalizada, esos motores no lo cargarían sin adaptación.
- Latencia y throughput: no disponibles. Para un encoder de 0,6B y secuencias de hasta 1024 tokens, se espera latencia de decenas de milisegundos por documento en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, se puede comparar con el propio backbone y con clasificadores genéricos, pero sin datos de rendimiento verificables:

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `cuongdk253/text-classifier` | Clasificador LoRA sobre Qwen3-Embedding-0.6B | 1024 tokens | No disponible | Hugging Face (0 descargas) |
| `Qwen/Qwen3-Embedding-0.6B` | Encoder de embeddings | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Clasificadores BERT vietnamitas (p. ej. PhoBERT) | Encoder + cabeza | Típicamente 256-512 tokens | Varía | Hugging Face |

La comparación de rendimiento con alternativas no está disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o verificar el repositorio antes de integrarlo en producción.
- El repositorio solo contiene el adaptador y la cabeza; requiere descargar `Qwen/Qwen3-Embedding-0.6B` del Hub, lo que añade una dependencia externa y posibles cambios de disponibilidad.
- Entrenado exclusivamente para vietnamita y para 10 clases concretas del dominio médico-asegurador; no generaliza a otros idiomas ni a otros tipos documentales sin reentrenamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea: la clase `unknown` y las confianzas bajas deben tratarse con umbrales y revisión humana.
- La caída de macro F1 en el backtest externo (0,8385) indica posible sensibilidad a cambios de distribución; conviene validar con datos propios antes de desplegar.
- Sin información sobre sesgos del corpus de entrenamiento ni sobre la composición del dataset, no se puede evaluar el sesgo por tipo de documento o por subpoblación.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación comunitaria.
- El pipeline declarado en el Hub es `fill-mask`, lo cual es incorrecto para un clasificador; puede confundir a herramientas automáticas que lean los metadatos.
- No hay soporte documentado para motores de inferencia de alto rendimiento (vLLM, TGI), lo que limita el escalado a través de `inference.py` personalizado.

## Enlaces

- Repositorio del modelo: https://huggingface.co/cuongdk253/text-classifier
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
