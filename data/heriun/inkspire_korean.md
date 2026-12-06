# HERIUN/inkspire_korean

## Resumen

InkSpire Korean es un adaptador LoRA de tipo r32 (71,2 M de parametros) entrenado sobre el modelo base FLUX.3-Image-Klein-Base de Black Forest Labs, especializado en la generacion de escritura manual coreana (hangul) con imitacion de estilo. Lo desarrolla el usuario HERIUN y reproduce en coreano el metodo InkSpire (Wang et al., ICLR 2026), un enfoque de sintesis de escritura que, a partir de una unica linea manuscrita de referencia y su transcripcion, genera nuevas frases con el mismo estilo caligrafico.

El modelo resuelve un problema concreto: la generacion de texto manuscrito sintetico en hangul con control de estilo, algo relevante para aumentacion de datos de OCR, simulacion de formularios rellenados a mano y creacion de contenido tipografico personalizado. A diferencia de los modelos autorregresivos de generacion de trazos, este opera como un pipeline de image-to-image de difusion sobre FLUX, condicionado por una imagen de contenido (la transcripcion renderizada con la fuente NanumGothic) y una mascara.

Con solo 78 descargas y 0 likes en el momento de la consulta, es un proyecto de investigacion reciente y de nicho, con licencia FLUX Kommunity (no comercial) y un repositorio de 0,3 GB que contiene los pesos LoRA en safetensors junto con una cache de embeddings de prompt vacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre transformer de difusion FLUX.3-Image-Klein-Base; pipeline image-to-image |
| Parametros totales | 71,2 M (adaptador LoRA); pesos del modelo base no incluidos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de tokens de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos LoRA en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | coreano (ko) |
| Licencia | FLUX Kommunity License (uso no comercial) |
| Formato de pesos | pytorch_lora_weights.safetensors + klein_empty_prompt.pt |
| Entrenamiento | 13 000 pasos sobre renderizados de fuentes publicas coreanas |
| Tamano del repositorio | 0,3 GB |
| Modelo base | black-forest-labs/flux-3-image-klein-base |
| Libreria | diffusers |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 insertado en el transformer de difusion del modelo base FLUX.3-Image-Klein-Base, que actua como generador de imagen condicionado. El pipeline no es texto-a-imagen clasico: recibe tres entradas: un lienzo X con la linea manuscrita de referencia en la parte superior y espacio vacio debajo, una imagen de contenido Xc donde se dibuja con la fuente NanumGothic tanto la transcripcion de la referencia como la frase objetivo dentro de cajas de caracteres, y una mascara. La imagen Xc actua como correspondencia tipografica que permite al modelo transferir el estilo de la referencia a los glifos objetivo. El ancho de la linea generada se ajusta mediante el parametro `ref_width`, calculado como la relacion entre el ancho de la escritura manual y el ancho tipografico de la referencia.

El entrenamiento se realizo durante 13 000 pasos sobre renderizados de fuentes publicas coreanas (16 familias tipograficas en el conjunto de evaluacion held-out), sin incluir datos de escritura manual real en el entrenamiento. La innovacion principal es el uso de CFG de contenido (`cfg=2.0`, `uncond="gen"`), que equilibra fidelidad de caracteres y preservacion de estilo: con CFG activo mejora la precision de lectura pero se degrada la similitud de estilo (HWD), y viceversa. El modelo base se descarga automaticamente tras aceptar sus terminos, y el LoRA se carga con la libreria diffusers. Se proporciona ademas una cache de embeddings de prompt vacio (`klein_empty_prompt.pt`) que evita cargar el codificador de texto.

## Capacidades

- Generacion de lineas de escritura manual en hangul imitando el estilo de una referencia dada.
- Transferencia de estilo caligrafico condicionada por transcripcion: requiere el texto exacto de la linea de referencia para replicar el estilo.
- Generacion sin transcripcion de referencia: produce caracteres mas precisos pero practicamente sin estilo (CER 0,033 frente a 0,168; HWD 1,98 frente a 1,38).
- Control de compromiso precision-estilo mediante el parametro `cfg` (1,0 sin CFG, 2,0 recomendado).
- Generacion reproducible por semilla: los errores de caracteres varian entre semillas, lo que permite reintentar cambiando `seed`.
- Flujo de correccion con OCR: regeneracion selectiva de palabras erroneas (`infer/fix.py`, funcion `gen_fix`), que reduce el CER en escritura manual real de 0,224 a 0,049.
- Ajuste automatico de ancho de linea mediante la relacion de anchos referencia/tipografia.
- No soporta tool calling, agentes, vision general ni audio; es un modelo generativo de imagen de dominio especifico.

## Casos de uso

- Aumentacion de datos para OCR de hangul manuscrito: generar miles de lineas con estilos variados a partir de unas pocas referencias reales, etiquetadas automaticamente con su transcripcion, para entrenar reconocedores. El CER de 0,0045 en fuentes held-out con cfg 2.0 lo hace adecuado para este fin.
- Simulacion de formularios rellenados a mano: el modelo mantiene el estilo en celdas de documentos con ruido de fondo (lineas de tabla, restos de escaneo), con CER de 0,180 en 286 celdas reales, sin producir paginas en blanco ni desbordamientos.
- Generacion de contenido tipografico personalizado: crear tarjetas, carteles o mensajes con la caligrafia de una persona a partir de una sola linea de muestra y su transcripcion.
- Prototipado de fuentes y estilos caligraficos: explorar variantes de un estilo manuscrito antes de digitalizarlo como fuente.
- Pruebas de robustez de sistemas de reconocimiento: generar entradas adversariales o de baja calidad (referencias borrosas, trazos a lapiz) para evaluar la tolerancia de pipelines de OCR.
- Recreacion de documentos historicos o personales: reconstruir frases con la caligrafia de una persona fallecida a partir de una muestra escaneada, siempre que se respete la licencia no comercial.
- Investigacion en sintesis de escritura: comparar el enfoque de difusion con alternativas autorregresivas (el autor publica `HERIUN/eruku_korean` entrenado con los mismos datos) para estudiar el compromiso entre precision y estilo.

## Benchmarks y rendimiento

Los resultados proceden de la model card del autor. La metrica CER (tasa de error de caracteres) se mide con PP-OCRv6 afinado para hangul impreso y manuscrito (recognizador privado, no publico). HWD es la distancia de estilo de escritura (menor es mejor). Se compara con Eruku Korean, modelo autorregresivo entrenado con los mismos datos.

| Evaluacion | InkSpire cfg 2.0 | InkSpire cfg 1.0 | Eruku Korean |
|---|---|---|---|
| Fuentes held-out 16, n=300: CER / HWD | 0,0045 / 1,02 | 0,023 / 0,93 | 0,010 / 1,12 |
| Escritura manual real, generacion cruzada, n=20: CER / HWD | 0,071 / 0,89 | 0,246 / 0,66 | 0,014 / 1,02 |
| Celdas de formulario manuscrito real, n=286: CER / HWD | 0,180 / 1,31 | 0,417 / 1,13 | 0,711 / 1,91 |
| Lineas IAM, 2 925: HWD / FID | no disponible | 1,68 / 18,58 | 1,62 / 20,00 |

Observaciones del autor: con condicionamiento por fuente, cfg 2.0 supera a Eruku tanto en precision como en estilo; en escritura manual real de frases completas, Eruku es mas preciso porque InkSpire, entrenado solo con fuentes, copia formas de glifo fuera de distribucion. El HWD de escritura manual real se remidio el 2026-11-13 tras corregir un error de puntuacion por manchas de escaneo; los valores anteriores (1,2-1,6) estaban inflados.

## Requisitos de hardware

- El adaptador LoRA ocupa unos 0,3 GB, pero la inferencia requiere cargar el modelo base FLUX.3-Image-Klein-Base completo, cuyos requisitos de VRAM no se detallan en la informacion disponible.
- GPU recomendadas: no disponible de forma explicita; por el tipo de modelo base (transformer de difusion de gran tamano) se requiere una GPU con VRAM suficiente para FLUX, tipicamente A100, H100 o RTX 4090 en configuraciones cuantizadas, aunque el autor no lo especifica.
- No se confirma que quepa en GPU de consumo con cuantizacion; el autor no publica variantes GGUF ni cuantizadas del adaptador.
- Opciones de despliegue: codigo de inferencia propio en el repositorio de GitHub (`infer/inkspire.py`, clase `InkSpireGen`), con descarga automatica del modelo base via `huggingface_hub`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un pipeline de difusion de imagen).
- Dependencias: `diffusers`, `torch`, `numpy`, `Pillow`; fuente NanumGothic-Regular.ttf en `assets/fonts/label/` (debe coincidir con la usada en entrenamiento).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | CER (fuentes held-out) | HWD | Licencia |
|---|---|---|---|---|---|---|
| InkSpire Korean | LoRA sobre difusion FLUX | 71,2 M (adaptador) | Linea de referencia + transcripcion + mascara | 0,0045 (cfg 2.0) | 1,02 | FLUX Kommunity (no comercial) |
| Eruku Korean | Autorregresivo | no disponible | Referencia + texto | 0,010 | 1,12 | no disponible |
| InkSpire original (Wang et al.) | Difusion | no disponible | Referencia + transcripcion | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos reportados por el autor. No se dispone de datos de otros sistemas de sintesis de escritura hangul en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere la transcripcion exacta de la linea de referencia para preservar el estilo; sin ella, la escritura pierde casi por completo la caligrafia original.
- Entrenado exclusivamente con renderizados de fuentes: en escritura manual real de frases completas su precision (CER 0,071) queda por detras de un modelo autorregresivo (0,014), porque copia formas de glifo fuera de distribucion.
- El compromiso entre precision y estilo es inevitable: cfg alto mejora la legibilidad pero degrada el estilo, y cfg bajo lo contrario.
- Los errores de caracteres varian entre semillas; se recomienda regenerar cambiando `seed` o usar el flujo de correccion con OCR.
- Las referencias borrosas o a lapiz producen salidas tambien borrosas, porque el modelo imita la densidad de tinta.
- El reconocedor usado para calcular el CER es privado y no reproducible por terceros, lo que limita la verificacion independiente de las metricas.
- Licencia FLUX Kommunity: uso no comercial; cualquier despliegue comercial requiere atencion a los terminos del modelo base y del adaptador.
- Solo soporta coreano; no hay capacidades multilingues ni de otro tipo.
- Proyecto con muy poca traccion (78 descargas, 0 likes) y sin validacion externa; tratar las metricas como resultados del autor.
- Riesgo de alucinacion tipografica: puede generar glifos inexistentes o deformados en estilos muy alejados de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HERIUN/inkspire_korean
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Codigo de entrenamiento y experimentos: https://github.com/HERIUN/Inkspire_korean_finetuning
- Demo (seleccion de modelo con Eruku): https://huggingface.co/spaces/HERIUN/eruku_korean_demo
- Modelo autorregresivo comparable: https://huggingface.co/HERIUN/eruku_korean
- Paper InkSpire (Wang et al., ICLR 2026): https://openreview.net/forum?id=FBPuLChGNX
- Fuente NanumGothic (SIL OFL 1.1): https://hangeul.naver.com/font
