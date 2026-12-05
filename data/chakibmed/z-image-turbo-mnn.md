# chakibmed/z-image-turbo-mnn

## Resumen

Z-Image-Turbo MNN es una conversion del modelo de generacion de imagenes Z-Image-Turbo (desarrollado por Tongyi-MAI, el laboratorio de IA de Alibaba) al formato MNN de Alibaba, con cuantizacion de pesos a int8 e int4, disenada para ejecutar el pipeline completo de text-to-image en la GPU de un telefono Android mediante MNN 3.6.1 con backend OpenCL. No se trata de un modelo nuevo: es un conjunto de grafos convertidos que reproducen el modelo base en hardware movil.

El repositorio lo publica el usuario chakibmed y contiene los grafos que sostienen los dos modos GPU de una aplicacion Android de Z-Image: un modo "Best" con pesos DiT en int8 (un chunk cargado a la vez) y un modo "Fast" con pesos DiT en int4 (todos los chunks residentes en memoria). El objetivo es demostrar que un modelo de difusion text-to-image de la familia Z-Image puede ejecutarse de forma totalmente local en un telefono, sin servidor.

La relevancia actual reside en la viabilidad de la inferencia on-device de modelos generativos de imagen: los tiempos medidos (en torno a 4-5 minutos por imagen en un Nothing Phone (3)) son lentos frente a la nube, pero validan la ruta tecnica de cuantizacion agresiva y particionado de grafos para hardware con memoria limitada. El repositorio no incluye el codigo de inferencia, por lo que debe tratarse como un conjunto de pesos convertidos y no como un pipeline listo para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) del modelo Z-Image-Turbo, convertido a grafos MNN; text encoder Qwen3 y VAE decoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (conjunto "Best", unos 11 GB), int4 (DiT del conjunto "Fast", 3,2 GB), fp16 con computo fp32 en el VAE decoder, algunos grafos auxiliares en fp32 |
| Idiomas soportados | no disponible (el pipeline text-to-image hereda los del text encoder Qwen3 del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | MNN (`.mnn` y ficheros `.weight`), grafos particionados en chunks |

## Arquitectura y entrenamiento

El modelo subyacente, Z-Image-Turbo, es un modelo de difusion con arquitectura DiT (diffusion transformer) para generacion de imagenes a partir de texto, acompanado de un text encoder basado en Qwen3 y un VAE decoder. Este repositorio no entrena nada: parte de los pesos de Z-Image-Turbo y los convierte mediante la ruta PyTorch -> ONNX (exportador dynamo, opset 18) -> `MNNConvert -f ONNX --weightQuantBits 8` (o 4). La tokenizacion, el scheduler y la generacion de ruido los realiza la aplicacion anfitriona, no los grafos.

La innovacion tecnica esta en el particionado y la cuantizacion: el text encoder Qwen3 se divide en 5 chunks int8; el DiT en 6 chunks, con dos variantes (int8 e int4); y se anaden grafos auxiliares (`cap_embed`, `img_embed`, `dit_temb`, `cap_refine`, `noise_refine`, `final`) y un VAE decoder con pesos fp16 y computo fp32. Los grafos `-lowmem` estan pensados para el modo `Memory_Low` de MNN, que carga un chunk del DiT cada vez para reducir el pico de memoria. No se documentan datos de entrenamiento, numero de tokens ni procesos de RLHF/DPO, ya que corresponden al modelo base y no a esta conversion.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image) mediante el pipeline Z-Image-Turbo.
- Ejecucion completamente on-device en GPU de telefono Android a traves de MNN con backend OpenCL.
- Dos modos de inferencia: "Best" (DiT int8, menor uso de memoria, un chunk a la vez) y "Fast" (DiT int4, todos los chunks residentes).
- Cuantizacion mixta: int8/int4 en los bloques pesados, fp16 con computo fp32 en el VAE decoder.
- Verificacion numerica por grafo frente a la referencia bf16 en `check.json` (cosine, L2 relativa, max abs).
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento explicito; son capacidades ajenas al proposito de esta conversion.

## Casos de uso

- Generacion de imagenes offline en movil: una aplicacion Android puede producir imagenes a partir de prompts sin conexion a internet, usando los grafos int8 o int4 segun la memoria disponible del dispositivo.
- Prototipado de apps creativas on-device: desarrolladores que quieran integrar generacion de imagen local en una app de edicion o diseno pueden reutilizar estos grafos como base y aportar su propio codigo de tokenizacion, scheduler y ruido.
- Investigacion en cuantizacion de modelos de difusion: el repositorio sirve para estudiar el impacto de int8 e int4 en la calidad de un DiT, comparando los resultados de `check.json` con la referencia bf16.
- Evaluacion de MNN como runtime movil: permite medir el rendimiento de MNN 3.6.1 OpenCL con modelos de difusion particionados en chunks y el modo `Memory_Low`.
- Demostraciones de privacidad por diseno: al ejecutarse en el dispositivo, los prompts y las imagenes no salen del telefono, lo que encaja en escenarios con requisitos de confidencialidad.
- Benchmarking de hardware movil: los tiempos medidos (unos 4,7 min en modo Best y 4,2 min en modo Fast en un Nothing Phone (3), SM8735) permiten comparar la capacidad de distintas GPU moviles para cargas de difusion.
- Base para portar Z-Image-Turbo a otros backends: la cadena de conversion PyTorch -> ONNX -> MNN documentada puede replicarse para otros runtimes o plataformas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. La model card indica que la calidad se juzgo "a ojo" contra la referencia bf16 en Mac y se considero "aceptable", sin puntuacion de benchmark. Si se documentan comprobaciones numericas por grafo en `check.json`, y se advierte que algunos grafos no alcanzan el umbral estricto frente a bf16.

| Medicion | Modo Best (int8) | Modo Fast (int4) |
|---|---|---|
| Tiempo por imagen en la app | unos 4,7 min | unos 4,2 min |
| Dispositivo de medida | Nothing Phone (3), SM8735 | Nothing Phone (3), SM8735 |
| Tamano del conjunto DiT | no disponible (conjunto int8 total unos 11 GB) | 3,2 GB |

## Requisitos de hardware

- VRAM/memoria: el conjunto int8 completo ocupa unos 11 GB y el conjunto int4 del DiT unos 3,2 GB; la app necesita los grafos compartidos mas uno de los dos conjuntos DiT.
- GPU: disenado para GPU integradas de telefonos Android con soporte OpenCL; medido en un Nothing Phone (3) con SoC SM8735.
- Consumer GPU: no esta pensado para GPU de escritorio; la ejecucion de referencia se hizo en Mac con bf16.
- Despliegue: MNN 3.6.1 con backend OpenCL y modo `Memory_Low` para los grafos `-lowmem`; no se soportan vLLM, llama.cpp, Ollama ni TGI, que no aplican a grafos MNN de difusion.
- Latencia: en torno a 4,2-4,7 minutos por imagen en el dispositivo medido; no se documenta throughput mas alla de esa cifra.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Z-Image-Turbo (original, Tongyi-MAI) | DiT text-to-image en PyTorch | prompt de texto | Apache-2.0 | Hugging Face |
| Z-Image-Turbo MNN (este repositorio) | Conversion MNN int8/int4 para Android | prompt de texto (gestionado por la app) | Apache-2.0 | Hugging Face, sin codigo de inferencia publicado |
| Otros text-to-image on-device | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a la relacion con el modelo base.

## Limitaciones y advertencias

- No es un pipeline listo para ejecutar: el codigo de inferencia no esta publicado y el repositorio es un conjunto de pesos convertidos; tokenizacion, scheduler y ruido corren en la app anfitriona.
- Calidad no validada con benchmarks: la evaluacion fue visual y "aceptable"; algunos grafos no alcanzan el umbral estricto frente a bf16 segun `check.json`.
- Rendimiento muy lento para produccion interactiva: varios minutos por imagen en el dispositivo medido.
- Requisitos de memoria elevados: el conjunto int8 ronda los 11 GB, lo que puede exceder la memoria de muchos telefonos; el modo int4 reduce el DiT a 3,2 GB pero con mayor perdida de calidad potencial.
- Idiomas no documentados: no se especifican los idiomas soportados por el pipeline.
- Dependencia de MNN 3.6.1 y OpenCL: cambios de version o falta de soporte OpenCL en el dispositivo pueden romper la ejecucion.
- Licencia Apache-2.0 permite uso comercial, pero al ser una version modificada de Z-Image-Turbo conviene revisar el fichero `LICENSE` y los terminos del modelo base.
- Riesgo de sesgos y alucinacion visual heredado del modelo base, no evaluado en esta conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chakibmed/z-image-turbo-mnn
- Modelo base Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- MNN (repositorio oficial): https://github.com/alibaba/MNN
