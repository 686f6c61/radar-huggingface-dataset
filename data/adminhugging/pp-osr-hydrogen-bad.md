# AdminHugging/PP-OSR-Hydrogen-Bad

## Resumen

PP-OSR-Hydrogen-Bad es un modelo vision-language de tipo captioning desarrollado por el usuario AdminHugging bajo el paraguas "ppai". Se trata de la version "mala" (bad) de PP-OSR-Hydrogen, publicada deliberadamente como resultado negativo: el autor documenta que aumentar el tamano (de 50M a 73,86M parametros) y los pasos de entrenamiento empeoro el rendimiento en lugar de mejorarlo. El modelo combina un encoder visual ViT de 7,26M parametros con un decodificador de texto de 66,6M, y fue entrenado sobre 30.000 imagenes de COCO con 149.996 subtitulos durante 45.000 pasos.

La relevancia de esta ficha no reside en su calidad como modelo, sino en su valor como caso de estudio de sobreajuste: el loss de entrenamiento cayo hasta 0,8 (nivel de memorizacion literal) mientras las metricas en held-out (BLEU-4 4,32, CIDEr 10,72, ROUGE-L 23,47) quedaron por debajo de su predecesor de 50M. El autor lo publica como advertencia metodologica para la comunidad.

El modelo esta pensado exclusivamente para investigacion sobre entrenamiento de modelos pequenos de vision-lenguaje y no deberia usarse en produccion. La arquitectura custom `ppai` requiere `trust_remote_code=True` y no es compatible con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language encoder-decoder custom (`ppai`): ViT + decodificador de texto transformer |
| Parametros totales | 73.863.842 (73,86M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; sin GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Desglose interno segun la model card: vision ViT 128x128, patch 8, d=384, 4 capas, 7,26M parametros; texto d=512, FFN 1792, vocabulario 16.384, 17 capas, 66,6M parametros.

## Arquitectura y entrenamiento

La arquitectura es un hibrido vision-language con un encoder ViT que procesa imagenes de 128x128 pixeles con patches de 8x8 y dimension oculta 384 en 4 capas, conectado a un decodificador de texto de 17 capas con d=512, FFN de 1792 y vocabulario de 16.384 tokens. La implementacion no forma parte de transformers y requiere cargar codigo remoto (`trust_remote_code=True`). El pipeline declarado es text-generation con capacidades de image-captioning.

El entrenamiento uso 30.000 imagenes del split train de COCO con 149.996 subtitulos, durante 45.000 pasos (aproximadamente 3,6 epocas), con learning rate 1,5e-4 y scheduler cosine. El loss de entrenamiento descendio de 9,7 a 0,8, lo que el autor identifica como evidencia de memorizacion literal. No se aplico aumento de datos (data augmentation), factor que el autor senala como causa principal del sobreajuste junto con el exceso de epocas para un modelo de 74M sin regularizacion. No se menciona uso de RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Generacion de subtitulos de imagenes (image captioning) en ingles.
- Procesamiento de imagenes de 128x128 pixeles en formato RGB normalizado a [-1, 1].
- Decodificacion autoregresiva token a token con logits del modelo.
- Generacion de texto condicionada a pixel_values mediante la API de transformers.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta thinking mode, audio ni video.
- Multilingue: solo ingles.

## Casos de uso

- Estudio de sobreajuste en modelos pequenos: util como caso controlado para comparar curvas de loss frente a metricas held-out y demostrar por que hay que parar por validacion y no por el ultimo paso.
- Docencia sobre data augmentation: sirve para ilustrar el impacto de no aplicar augmentacion en un dataset de 150k subtitulos con 3,6 epocas.
- Referencia negativa en papers: el autor lo ofrece como baseline "malo" documentado con metricas (BLEU-4 4,32, CIDEr 10,72, ROUGE-L 23,47) para comparaciones.
- Reproduccion de pipelines de captioning minimos: el snippet de la model card muestra como integrar un encoder visual y un decodificador de texto en un bucle autoregresivo basico con transformers.
- Pruebas de robustez de infraestructura: validar el manejo de `trust_remote_code=True` y arquitecturas custom en entornos de despliegue.
- Analisis de degradacion cualitativa: el ejemplo de la model card (bicicleta con reloj en la rueda descrita como "plane flying in the sky with a ferris wheel in the background") permite estudiar alucinacion y verbosidad excesiva.

No se recomienda su uso en produccion para captioning real, atencion al cliente, accesibilidad automatica ni generacion de metadatos, dado que su rendimiento es inferior al de su predecesor de 50M y muy inferior a ViT-GPT2, BLIP-base o GIT-base.

## Benchmarks y rendimiento

Evaluacion sobre 150 imagenes de COCO no vistas por esta version, segun la model card:

| Modelo | Parametros | BLEU-4 | CIDEr | ROUGE-L |
|---|---:|---:|---:|---:|
| PP-OSR-Hydrogen-Bad (esta) | 73,86M | 4,32 | 10,72 | 23,47 |
| PP-OSR-Hydrogen (50M) | 50,00M | 5,95 | 11,82 | 25,62 |
| ViT-GPT2 | ~180M | 24,94 | 76,83 | 43,36 |
| BLIP-base | ~990M | 25,44 | 74,07 | 44,21 |
| GIT-base | ~177M | 10,37 | 40,77 | 30,98 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (73,86M parametros, ~0,3 GB de pesos) mas el buffer de activaciones del ViT para una imagen de 128x128.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs integradas o en CPU.
- Opciones de despliegue: unicamente transformers con `trust_remote_code=True`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI documentado.
- Latencia y throughput: no disponibles en la informacion proporcionada; el bucle autoregresivo de la model card genera hasta 20 tokens por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU-4 (COCO held-out) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| PP-OSR-Hydrogen-Bad | 73,86M | no disponible | 4,32 | apache-2.0 | Hugging Face |
| PP-OSR-Hydrogen | 50,00M | no disponible | 5,95 | no disponible | Hugging Face |
| ViT-GPT2 | ~180M | no disponible | 24,94 | no disponible | Hugging Face |
| BLIP-base | ~990M | no disponible | 25,44 | no disponible | Hugging Face |
| GIT-base | ~177M | no disponible | 10,37 | no disponible | Hugging Face |

La comparativa se limita a las metricas reportadas por el autor; no se dispone de datos de contexto ni de otros benchmarks para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sobreajuste severo documentado por el propio autor: loss de entrenamiento de 0,8 con metricas held-out inferiores a un modelo de 50M.
- Alucinacion frecuente: el ejemplo de la model card muestra descripcion de objetos inexistentes y verbosidad anadida.
- Solo ingles; no soporta otros idiomas.
- Resolucion de entrada limitada a 128x128 pixeles, lo que restringe el detalle capturado.
- Requiere `trust_remote_code=True`, con el riesgo de seguridad que implica ejecutar codigo del repositorio.
- Sin soporte en llama.cpp ni en runtimes de inferencia estandar, lo que complica el despliegue.
- No apto para uso en produccion; el autor lo publica como resultado negativo y recomienda usar PP-OSR-Hydrogen (50M) como version operativa.
- Licencia apache-2.0 permite uso comercial, pero el rendimiento hace inviable cualquier aplicacion real.
- No se han documentado sesgos especificos mas alla de los inherentes al dataset COCO.

## Enlaces

- Hugging Face: https://huggingface.co/AdminHugging/PP-OSR-Hydrogen-Bad
- Modelo predecesor recomendado: https://huggingface.co/AdminHugging/PP-OSR-Hydrogen
