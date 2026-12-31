# ayameRushia/gliner-multi-v2.1-indonesian

## Resumen
gliner-multi-v2.1-indonesian es un ajuste fino de GLiNER multi v2.1 (arquitectura GLiNER, reconocimiento de entidades nombradas de tipo zero-shot basado en transformer encoder) realizado por el usuario ayameRushia para indonesio formal y coloquial, manteniendo competencia en ingles. Resuelve la extraccion de entidades sin necesidad de fijar de antemano el conjunto de etiquetas: el usuario declara los tipos de entidad en tiempo de inferencia, en indonesio o en ingles, y el modelo los localiza en el texto.

El modelo pesa 288.949.504 parametros (1,2 GB en el repositorio, pesos en safetensors y precision completa) y procesa hasta 384 palabras por pasada, detectando entidades de hasta 12 palabras. El ajuste se realizo sobre 28.406 filas con aproximadamente dos tercios de texto en indonesio y un tercio en ingles, combinando corpus web y de noticias (fiNERweb, NERGrit y KEPS).

Es relevante porque cubre el hueco de NER zero-shot de calidad en indonesio: en IDNER News 2K, un test no visto en entrenamiento, sube de 0,791 F1 del modelo base a 0,842 F1, y mantiene e incluso mejora ligeramente el rendimiento en ingles (CrossNER: 0,695 frente a 0,655). Se distribuye bajo licencia CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (GLiNER, NER zero-shot) |
| Parametros totales | 288.949.504 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 384 palabras por pasada; entidades de hasta 12 palabras |
| Tipos de cuantizacion | fp32 (pesos publicados), fp16 soportado (sin perdida de F1); int8 no apto (el modelo no detecta entidades) |
| Idiomas soportados | Indonesio (formal y coloquial), ingles |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (libreria gliner); exportacion a ONNX documentada |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura GLiNER de urchade/gliner_multi-v2.1 (referencia arXiv:2311.08526): un encoder transformer que empareja representaciones de tokens con representaciones de etiquetas, lo que permite reconocimiento de entidades zero-shot con etiquetas arbitrarias declaradas en inferencia. El ajuste mantuvo congelados los embeddings de palabras.

El entrenamiento consistio en 3 epocas (mejor resultado de 5 evaluadas en desarrollo) sobre 28.406 filas, con learning rate de 5e-6 para el encoder y 1e-5 para el resto de capas, schedule lineal con 10 % de warmup y batch size 8. Los datos provienen de fiNERweb (parte indonesia, licencia MIT), NERGrit (parte de entrenamiento, BSD 3-Clause) y KEPS (parte de entrenamiento, reetiquetada), con aproximadamente dos tercios de indonesio y un tercio de ingles medido en palabras. No se menciona el uso de RLHF o DPO, algo esperable en un modelo discriminativo de token classification.

## Capacidades
- Reconocimiento de entidades nombradas zero-shot: el usuario define las etiquetas en tiempo de ejecucion, en indonesio o en ingles.
- Deteccion de 14 tipos de entidad cubiertos en NERGrit (persona, organizacion, localizacion, fecha, numero, cantidad, producto, cargo, evento, porcentaje, dinero, tiempo, ley, entre otros).
- Manejo de texto web y de noticias en indonesio formal y coloquial; el modelo card indica que la calidad en coloquial no esta evaluada.
- Compatibilidad con ingles (etiquetas en ingles y textos en ingles, evaluado en CrossNER).
- Extraccion de entidades de hasta 12 palabras sobre ventanas de hasta 384 palabras.
- No incluye tool calling, generacion de texto ni razonamiento multi-paso: es un modelo de token classification.

## Casos de uso
- Extraccion de entidades en noticias indonesias: procesar articulos en ventanas de 384 palabras para poblar bases de conocimiento con personas, organizaciones y localizaciones con umbral 0,8, donde el modelo alcanza 0,842 F1 en IDNER.
- Procesado de resenas y foros coloquiales: detectar productos, dinero y fechas en texto informal de usuarios con etiquetas declaradas en indonesio (producto, uang, tanggal); el modelo card advierte que no hay evaluacion especifica en coloquial.
- Analisis financiero de documentos: extraer cantidades monetarias (F1 0,961 en NERGrit para money), porcentajes (0,955) y fechas (0,958), utiles en facturacion o informes en indonesio.
- Enriquecimiento de datos para pipelines de busqueda: anotar automaticamente corpus indonesios con entidades antes de indexarlos en motores de busqueda o bases vectoriales.
- Procesado en tiempo real de baja latencia: con ONNX fp32 en GPU se obtienen 8 ms por frase, adecuado para clasificado en linea de flujos de texto sin GPU de gran memoria.
- Despliegue en CPU sin GPU: con ONNX fp32 sobre CPU se procesa una frase en 43 ms, viable para lotes nocturnos o entornos sin acelerador.
- Transferencia a ingles: al mantener 0,695 F1 en CrossNER (mejor que el base, 0,655), sirve como unico modelo de NER multilingue para sistemas que mezclan contenido indonesio e ingles.

## Benchmarks y rendimiento

F1 sobre conjuntos de test (inicio, fin y etiqueta exactos):

| Test set | Datos usados en entrenamiento | GLiNER multi v2.1 | Este modelo |
|---|---|---|---|
| IDNER News 2K (indonesio, persona/organizacion/localizacion) | no | 0,791 | 0,842 |
| NERGrit (test, 14 tipos) | si (parte de train) | 0,539 | 0,864 |
| CrossNER (ingles, media de 5 temas) | no | 0,655 | 0,695 |

Desglose por tipo en NERGrit:

| Tipo | Ejemplos | GLiNER multi v2.1 | Este modelo |
|---|---|---|---|
| location | 1.674 | 0,752 | 0,876 |
| person | 1.311 | 0,709 | 0,962 |
| organization | 1.295 | 0,612 | 0,824 |
| number | 984 | 0,017 | 0,880 |
| date | 725 | 0,260 | 0,958 |
| quantity | 257 | 0,000 | 0,620 |
| product | 226 | 0,250 | 0,527 |
| position | 208 | 0,009 | 0,663 |
| event | 178 | 0,433 | 0,697 |
| percentage | 165 | 0,844 | 0,955 |
| money | 115 | 0,500 | 0,961 |
| time | 106 | 0,000 | 0,953 |
| law | 32 | 0,305 | 0,538 |

Rendimiento segun precision y runtime (RTX 3050 8 GB y Ryzen 5 4500, 3 tipos de entidad):

| Version | Plataforma | Una frase | Texto de 300 palabras | Frases/s (lotes de 32) | Memoria |
|---|---|---|---|---|---|
| PyTorch fp32 | GPU | 21 ms | 78 ms | 129 | 2,1 GB |
| PyTorch fp16 | GPU | 22 ms | 46 ms | 349 | 1,3 GB |
| ONNX fp32 | GPU | 8 ms | 74 ms | 170 | 3,1 GB |
| ONNX fp16 | GPU | 9 ms | 53 ms | 291 | 2,1 GB |
| PyTorch fp32 | CPU | 121 ms | 842 ms | 8 | 3,1 GB |
| ONNX fp32 | CPU | 43 ms | 813 ms | 8 | 3,1 GB |

La version fp16 y ONNX reproducen 99,6-99,9 % de las mismas entidades que PyTorch fp32. El archivo ONNX pasa de 1.157 MB a 580 MB. Nota: la puntuacion de NERGrit esta favorecida porque parte del entrenamiento proviene del mismo dataset; no es comparable con cifras publicadas de NERGrit.

## Requisitos de hardware
- Memoria en GPU: 2,1 GB en PyTorch fp32 y 1,3 GB en PyTorch fp16 (medido en RTX 3050 de 8 GB); ONNX fp32 requiere 3,1 GB y ONNX fp16 2,1 GB.
- Memoria en CPU: 3,1 GB de RAM en PyTorch fp32 y ONNX fp32; 2,7 GB en ONNX fp16.
- GPU recomendadas: funciona en cualquier GPU con al menos 2-3 GB de VRAM; el autor lo probo en una RTX 3050 de 8 GB. Para lotes grandes y textos de 300 palabras se recomienda fp16 en PyTorch, con 349 frases/s en la RTX 3050.
- Cabe en GPU de consumo: si, desde 3 GB de VRAM (fp16) hasta 4 GB (fp32/ONNX).
- Despliegue: libreria gliner (PyTorch) y exportacion a ONNX documentada en QUANTIZE.md; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia: 8 ms por frase en ONNX GPU, 43 ms en ONNX CPU, 121 ms en PyTorch CPU (RTX 3050 / Ryzen 5 4500).
- Evitar int8: la cuantizacion de 8 bits rompe el modelo (no detecta entidades a los umbrales recomendados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NER multilingue zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ayameRushia/gliner-multi-v2.1-indonesian | 288.949.504 | 384 palabras | id (formal/coloquial) y en; 0,842 F1 en IDNER, 0,695 F1 en CrossNER | CC BY-SA 4.0 | Hugging Face (libreria gliner) |
| urchade/gliner_multi-v2.1 | no disponible | no disponible | id y en; 0,791 F1 en IDNER, 0,655 F1 en CrossNER | no disponible | Hugging Face |
| NERGrit (modelos especificos de indonesio) | no disponible | no disponible | conjunto de etiquetas fijo, no zero-shot | no disponible | no disponible |

Comparado con su modelo base, este ajuste gana 0,051 F1 en IDNER, 0,040 F1 en CrossNER y amplia la cobertura de tipos numericos y temporales en NERGrit (de 0,017 a 0,880 en number; de 0,260 a 0,958 en date).

## Limitaciones y advertencias
- No existe set de test para indonesio coloquial: el rendimiento en texto informal no esta medido, solo se anuncia soporte.
- Riesgo de falsos positivos con umbrales bajos, especialmente al pedir tipos ausentes en el texto; el autor recomienda 0,8 para persona, organizacion y localizacion y 0,6 para el resto.
- Rendimiento bajo en algunas categorias: product (0,527), law (0,538) y quantity (0,620) en NERGrit, por lo que estos tipos requieren revisión humana.
- La metrica de NERGrit esta inflada por solapamiento de datos de entrenamiento con el test; las sentencias con texto compartido se eliminaron y algunas etiquetas se corrigieron, por lo que no es comparable con otras publicaciones.
- Limite de ventana de 384 palabras y de entidad de 12 palabras: textos largos deben trocearse y pueden partir entidades.
- La cuantizacion int8 inutiliza el modelo; solo fp32, fp16 y ONNX son seguros.
- Licencia CC BY-SA 4.0: obliga a atribucion y a compartir derivados bajo la misma licencia, con implicaciones para uso comercial (ShareAlike).
- Modelo discriminativo: no genera texto, no soporta tool calling ni razonamiento multi-paso.

## Enlaces
- Hugging Face: https://huggingface.co/ayameRushia/gliner-multi-v2.1-indonesian
- Modelo base: https://huggingface.co/urchade/gliner_multi-v2.1
- Guia de cuantizacion: https://huggingface.co/ayameRushia/gliner-multi-v2.1-indonesian/blob/main/QUANTIZE.md
- Paper GLiNER: https://arxiv.org/abs/2311.08526
- Dataset fiNERweb: https://huggingface.co/datasets/whoisjones/fiNERweb
- Dataset NERGrit: https://huggingface.co/datasets/SEACrowd/nergrit
- Dataset KEPS: https://huggingface.co/datasets/SEACrowd/keps
- Dataset pile-mistral-v0.1: https://huggingface.co/datasets/urchade/pile-mistral-v0.1
