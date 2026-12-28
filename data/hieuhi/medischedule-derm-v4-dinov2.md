# hieuhi/medischedule-derm-v4-dinov2

## Resumen
`hieuhi/medischedule-derm-v4-dinov2` es un modelo de clasificacion de imagenes dermatologicas 14 clases descrito en la model card como un fine-tune de DINOv2-base (336x336) para el servicio MediSchedule. El checkpoint clasifica lesiones y cuadros cutaneos frecuentes (acne, dermatitis, psoriasis, urticaria, herpes zoster, tiña, entre otros) usando una taxonomia controlada de 14 etiquetas, orientada a la triage inicial en atencion primaria o teledermatologia. Es relevante dentro de dicho entramado porque el propio autor reporta que el clasificador alcanza un Top-1 de zona de validacion de 0,7844 y Top-3 de 0,9118, con una calibracion de temperatura de 1,2 que el servicio `ai-service` carga automaticamente; por si solo, el modelo no aporta chat ni razonamiento multimodal.

La model card se publica en vietnamita y no incluye README en castellano, fuentes completas de evaluacion ni la licencia. El autor advierte explicitamente que el modelo solo sirve como referencia para la derivacion especializada inicial y no sustituye el diagnostico medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2-base (vision transformer, 336x336 px) |
| Parametros totales | 86.601.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen; resolucion de entrada 336 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; solo se indica que es PyTorch) |
| Idiomas soportados | no disponible; las etiquetas del dataset estan en ingles (`Eczema_Atopic`, `SkinCancer`, etc.) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento
El modelo es un clasificador de imagenes basado en un ViT DINOv2-base de 336x336 pixels y 86.601.998 parametros, partiendo de `alxfgh/dinov2-base-finetuned-dermnet-lr3-5-0.05wd-csr`. La cabecera de clasificacion emite 14 clases dermatologicas. Segun la model card, el fine-tune usa cinco fuentes "limpias" (SCIN, Fitzpatrick17k, DermNet-86, DermNet-23 y SD-198) y afirma que se excluyeron todas las imagenes de benchmark; no se detalla el numero de imagenes, la composicion por clase, el esquema de RLHF/DPO ni el numero de epocas.

Tanto el nombre del checkpoint como la documentacion indican la version `derm-v4` del sistema MediSchedule y una temperatura de calibracion de `1.2` que el servicio `ai-service` carga automaticamente. La model card recoge ademas una evaluacion sobre una validacion "Real-Phone" de SCIN (Top-1: 0,6030; Top-3: 0,8121), lo que hace explícito que el rendimiento cae en fotos de movil comparado con la validacion general (Top-1: 0,7844).

## Capacidades
- Clasificacion de imagenes dermatologicas en 14 clases: `Acne`, `Cellulitis_Bacterial`, `Contact_Dermatitis`, `Eczema_Atopic`, `Folliculitis_Furuncle`, `Herpes_Zoster`, `Lichen_Prurigo`, `Nail_Fungus`, `Psoriasis`, `Scabies_Bites`, `Seborrheic_Dermatitis`, `Tinea_Fungal`, `Urticaria`, `Warts_Molluscum`.
- Inferencia por imagen mediante pipeline `image-classification` de Hugging Face Transformers.
- Salida de probabilidades por clase apta para triage y derivacion; la model card reporta Top-1 y Top-3 como metricas principales.
- Calibracion de temperatura aplicada por el servicio (temperatura 1,2), segun la documentacion.
- Etiquetado en ingles, con un vocabulario cerrado y no extensible sin reentrenamiento.
- No documenta generacion de texto, razonamiento conversacional, tool calling, agentes, vision general, audio, thinking mode ni capacidades multilingues.

## Casos de uso
- Triaje inicial en teleconsulta de dermatologia: clasificar una fotografia enviada por el paciente y proponer una derivacion prioritaria frente a una revision rutinaria, usando la probabilidad Top-3 del modelo como bandera de diagnostico diferencial.
- Atencion primaria con apoyo de decision basico: sugerir una de las 14 categorias a partir de una imagen y una nota clinica, para reducir la variabilidad en la derivacion a especialista.
- Sistemas de cribado en campanas comunitarias como apoyo a personal no dermatologo, siempre con revision humana obligatoria.
- Cualificacion de imagenes en historiales clínicos: clasificar fotografias de lesiones almacenadas para indexarlas y buscarlas por patologia.
- Piloto de investigacion sobre dermatologia para validar el rendimiento por clase y por tono de piel usando el conjunto SCIN Real-Phone (`Top-1: 0,603`, `Top-3: 0,8121`).
- Integracion como componente de un servicio de backend (el propio MediSchedule `ai-service`) que expone la clasificacion a traves de una API y aplica la calibracion de temperatura.

## Benchmarks y rendimiento
Datos publicados en la model card:

| Evaluacion | Top-1 | Top-3 | Macro-F1 |
|---|---|---|---|
| Validacion general | 0,7844 | 0,9118 | 0,7865 |
| SCIN Real-Phone Val | 0,6030 | 0,8121 | no disponible |

No se proporcionan resultados comparativos frente a otros modelos en la informacion disponible, ni métricas por clase, matriz de confusion o tamaño del conjunto de validacion.

## Requisitos de hardware
- Modalidad de inferencia: clasificacion de una sola imagen a 336x336; el coste de VRAM es reducido respecto a un LLM.
- VRAM estimada: ~0,35 GB en fp32 solo para pesos (86,6 M de parametros) y ~0,18 GB en fp16/bf16, mas el overhead de PyTorch y las activaciones de un ViT a 336 px.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM para probar en fp16; A100, H100 o L40S para lote alto; RTX 4090/3090 y similares de consumo son suficientes para inferencia en tiempo real.
- Opciones de despliegue: pipeline `image-classification` de Hugging Face Transformers; exportacion a ONNX/TensorRT plausible pero no documentada; no hay GGUF ni mencion a llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles; con una GPU moderna, un ViT-base a 336 px suele quedar por debajo de decenas de milisegundos por imagen, pero esa cifra no aparece en la informacion proporcionada.

## Comparativa con modelos similares
No hay datos comparativos en la model card ni en la informacion disponible. Cualquier comparacion con DermNet-style clasificadores de vision o con el modelo base `alxfgh/dinov2-base-finetuned-dermnet-lr3-5-0.05wd-csr` exigiria replicar la evaluacion, que no se publica. Por tanto:

| Modelo | Arquitectura | Parametros | Contexto/entrada | Licencia | Resultados |
|---|---|---|---|---|---|
| `hieuhi/medischedule-derm-v4-dinov2` | DINOv2-base ViT | 86.601.998 | imagen 336x336 | no disponible | Top-1 0,7844; Top-3 0,9118; Macro-F1 0,7865 |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Uso clinico limitado: el propio autor indica que el modelo es solo una referencia para la derivacion especializada inicial y que no sustituye el diagnostico de un medico.
- Riesgo de error en fotos reales de movil: el Top-1 baja a 0,603 en SCIN Real-Phone frente a 0,784 en validacion general; la degradacion de dominio es notable.
- Taxonomia cerrada de 14 clases: las lesiones fuera de esas categorias (incluido melanoma y otras neoplasias) se forzaran a alguna de las etiquetas existentes, con riesgo de falsos positivos y falsos negativos.
- La model card es muy escueta y esta en vietnamita; no documenta composicion de datos, sesgos demograficos por tono de piel ni evaluacion por Fitzpatrick, pese a usar Fitzpatrick17k.
- Seguridad de imagenes: el modelo no valida que la imagen sea dermatologica ni rechaza entradas inadecuadas.
- Licencia no disponible en los metadatos del Hub: el uso comercial y la redistribucion no estan aclarados.
- Sin fecha de publicacion, versionado de datos ni resultados de seguimiento; el repo tiene 0 descargas y 0 likes, lo cual indica ausencia de escrutinio externo.
- No cribar como un producto sanitario: no se documentan marcas regulatorias (CE, MDR, FDA), gestion de radiologos/validacion procedimental ni gestion de datos personales en entornos clínicos.
- No se indican cuantizaciones ni formatos alternativos; el autor tampoco publica umbrales sugeridos para el triaje con la temperatura de 1,2, por lo que el usuario debe fijarlos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hieuhi/medischedule-derm-v4-dinov2
- Modelo base citado en la model card: https://huggingface.co/alxfgh/dinov2-base-finetuned-dermnet-lr3-5-0.05wd-csr
- Paper de DINOv2: no disponible en la informacion proporcionada.
- Repositorio, demo o blog de MediSchedule: no disponible en la informacion proporcionada.
