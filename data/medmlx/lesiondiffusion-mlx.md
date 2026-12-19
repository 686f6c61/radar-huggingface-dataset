# MedMLX/lesiondiffusion-mlx

## Resumen

LesionDiffusion es un modelo de difusión para síntesis de lesiones en imágenes de tomografía computarizada (CT), desarrollado originalmente por Wenhui Lei y colaboradores (Shanghai Jiao Tong University) y publicado en MICCAI 2025. Este repositorio, `MedMLX/lesiondiffusion-mlx`, es un reempaquetado de los pesos originales para su ejecución nativa en Apple Silicon mediante el framework MLX, manteniendo la licencia MIT de los autores originales.

El modelo resuelve el problema de la escasez de datos etiquetados en imagen médica: a partir de una CT y una máscara binaria de órgano alineada, genera una CT sintética con una lesión insertada y su máscara correspondiente. Esto permite aumentar datasets de entrenamiento para tareas de detección y segmentación de lesiones en hígado, riñón, pulmón y vejiga.

Con 416 millones de parámetros y un pipeline de image-to-image, está diseñado para investigación y educación en entornos con hardware Apple Silicon, no para uso clínico validado. Su relevancia actual radica en la combinación de un modelo de difusión médico con inferencia local en hardware de consumo (Mac con chip M-series), evitando el envío de datos médicos sensibles a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (componentes LMNet, LINet y VQ) |
| Parametros totales | 416.464.259 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiquetas de texto para control de lesión) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

LesionDiffusion es un modelo de difusión condicionada por texto para síntesis de lesiones en CT. La arquitectura se compone de los módulos LMNet, LINet y VQ (vector quantization), que permiten controlar el tipo de lesión mediante texto y su localización mediante máscaras de órgano. El pipeline es image-to-image: recibe una CT y una máscara binaria de órgano alineada en una rejilla RAS de 1 mm, y produce una CT sintética junto con la máscara de la lesión generada.

El entrenamiento original fue realizado por el equipo de Wenhui Lei y publicado en MICCAI 2025 (arXiv:2503.00741). No se dispone en la información proporcionada de detalles sobre el número de tokens, composición del dataset ni si se emplearon técnicas de RLHF o DPO. Los detalles completos del método de entrenamiento deben consultarse en el paper original. Este repositorio de MedMLX no reentrena el modelo: únicamente repaqueta los pesos liberados por los autores para MLX en Apple Silicon.

## Capacidades

- Generacion de imagenes CT sinteticas con lesiones insertadas en higado, rinon, pulmon y vejiga.
- Control textual del tipo de lesion (por ejemplo, `tumor`) y de su localizacion mediante mascaras de organo.
- Control de colocacion espacial de la lesion (`inside_parenchyma`), tamano de bounding box en milimetros y numero de pasos de difusion.
- Generacion reproducible mediante semilla (`seed`).
- Modo de inferencia condicionada (`inference_mode="conditioned"`).
- Salida conjunta de imagen sintetica y mascara de lesion.
- Soporte de ejecucion local en Apple Silicon via MLX y Metal.
- Integracion con CLI y servidor MCP de MedMLX.

## Casos de uso

- Aumento de datos para entrenamiento de detectores de lesiones: el modelo genera CT sinteticas con lesiones controladas en localizacion y tamano, ampliando datasets escasos de imagenes medicas etiquetadas para entrenar modelos de deteccion.
- Validacion de pipelines de segmentacion: insertar lesiones sinteticas en CT reales permite comprobar si un segmentador existente detecta lesiones en localizaciones y tamanos conocidos, sirviendo como test controlado.
- Investigacion en privacidad de datos medicos: al ejecutarse localmente en Apple Silicon, las CT de pacientes no salen del dispositivo, lo que facilita estudiar sintesis de lesiones sin exponer datos sensibles a servicios en la nube.
- Docencia en imagen medica: generar ejemplos sinteticos de lesiones hepaticas, renales, pulmonares o vesicales para ilustrar casos en formacion, sin depender de casos reales.
- Desarrollo de modelos de difusion medicos: el repositorio permite experimentar con los componentes LMNet, LINet y VQ en MLX para investigar variantes de sintesis condicionada por texto.
- Pruebas de estres de sistemas de lectura de CT: insertar lesiones de distintos tamanos y ubicaciones para evaluar la sensibilidad de herramientas de analisis ante casos sinteticos controlados.
- Prototipado de flujos de aumento de datos en pipelines de investigacion: integrar el modelo en scripts de Python (`lesiondiffusion_mlx.run`) para generar lotes de imagenes sinteticas con parametros reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 1,7 GB y los pesos suman 416 millones de parametros, por lo que la inferencia en precision completa requiere del orden de 1,7 GB de memoria unificada, mas el overhead de activaciones durante los pasos de difusion.
- GPU recomendadas: chips Apple Silicon con Metal (M-series). El modelo esta disenado para MLX, no para CUDA.
- Cabe en hardware de consumo: si, en Mac con Apple Silicon; no esta pensado para GPU NVIDIA.
- Opciones de despliegue: MLX nativo, CLI de MedMLX (`medmlx run lesiondiffusion`), paquete Python `lesiondiffusion-mlx>=0.5.0`, servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. El ejemplo de la model card usa `diffusion_steps=200`, lo que implica un coste de inferencia proporcional al numero de pasos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia cualitativa, el modelo original LesionDiffusion (HengruiTianSJTU) es la implementacion de referencia en PyTorch; este repositorio de MedMLX es un port a MLX con los mismos pesos y licencia MIT. No se dispone de informacion sobre otros modelos comparables de sintesis de lesiones en CT en el material consultado.

## Limitaciones y advertencias

- No validado para uso clinico: la model card indica explicitamente que es para investigacion y educacion.
- La salida sintetica no es ground truth: las imagenes y mascaras generadas no deben tratarse como datos reales de pacientes.
- Requiere entrada alineada: CT y mascara binaria de organo deben estar en una rejilla RAS de 1 mm; entradas mal alineadas degradan el resultado.
- Idiomas: solo ingles para las etiquetas de control textual.
- Sesgos: no se documentan sesgos especificos en la informacion disponible, pero al derivar de datos medicos reales puede heredar sesgos de poblacion del dataset original.
- Riesgo de alucinacion: como modelo generativo, puede producir lesiones morfologicamente irreales; no se han publicado metricas de fidelidad en esta informacion.
- Restricciones de licencia: MIT, permite uso comercial segun la licencia, pero la advertencia de no uso clinico prevalece como caveat de responsabilidad.
- Dependencia de plataforma: disenado para Apple Silicon y MLX; no es directamente ejecutable en CUDA sin portar.
- El repositorio es un reempaquetado: los pesos y el metodo son de los autores originales; cualquier cita debe referenciar su paper.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/lesiondiffusion-mlx
- Pagina del modelo en MedMLX: https://medmlx.org/models/lesiondiffusion-mlx/
- GitHub MedMLX: https://github.com/MedMLX/lesiondiffusion-mlx
- GitHub MedMLX CLI: https://github.com/MedMLX/medmlx
- Repositorio original: https://github.com/HengruiTianSJTU/LesionDiffusion
- Paper original (arXiv): https://arxiv.org/abs/2503.00741
- Paper original (DOI MICCAI): https://doi.org/10.1007/978-3-032-04971-1_31
- Pesos originales: https://drive.google.com/drive/folders/1n6_eAWhsHBFBYtDxPtp_FXp_tNHhOCHi
- Paper MedMLX: https://doi.org/10.64898/2026.10.28.26366762
- Documentacion de ejecucion: https://github.com/MedMLX/lesiondiffusion-mlx/blob/main/README.md#run
- Avisos legales: https://huggingface.co/MedMLX/lesiondiffusion-mlx/blob/main/NOTICE
