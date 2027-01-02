# kammakamma/KammaTidal

## Resumen

KammaTidal (`KAMMA-GAL-02`) es un clasificador de imagenes astronomicas desarrollado por kammakamma que detecta galaxias perturbadas y en proceso de fusion a partir de recortes en color de 96 x 96 pixeles del DESI Legacy Imaging Surveys DR10. El modelo es una red convolucional pequena que promedia las predicciones sobre cuatro rotaciones de la imagen de entrada, y se distribuye unicamente en formato safetensors con codigo de carga propio.

Se entrena sobre 3.200 galaxias de Galaxy Zoo DECaLS, 800 por clase (fusion, sin perturbacion, perturbacion mayor y perturbacion menor). La validacion cruzada por region del cielo reporta un 63 % de acierto global, con 75 % en fusiones, 71 % en perturbacion mayor y solo 41 % en perturbacion menor. Es relevante como ejemplo de modelo cientifico reproducible, ligero (ejecuta en CPU) y con licencia permisiva CC BY 4.0 para pesos y MIT para el codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional pequena (CNN) con promediado sobre cuatro rotaciones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 96 x 96 x 3 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiquetas en ingles) |
| Licencia | CC BY 4.0 (pesos y textos); MIT (codigo) |
| Formato de pesos | safetensors (cargados via `huggingface_hub` y `kamma_models.load`) |

## Arquitectura y entrenamiento

El modelo es una CNN pequena de clasificacion de imagenes que aplica un truco de invarianza a rotaciones: promedia la prediccion sobre cuatro rotaciones de la misma imagen. La entrada son recortes en color de DESI Legacy Survey DR10 de 96 x 96 pixeles, con anchura angular de 0.0009/z grados (rango 0.012 a 0.06).

El entrenamiento usa 3.200 galaxias de Galaxy Zoo DECaLS, 800 por clase, con etiquetas derivadas de la mayoria de votos de voluntarios. Las cifras reportadas proceden de validacion cruzada por region del cielo con todos los pasos de entrenamiento dentro de cada fold; el archivo publicado se reentreno despues con todos los objetos. No se documentan detalles adicionales sobre numero de tokens, aumentos de datos, RLHF/DPO ni funciones de perdida. Un experimento de control sin forma (solo colores) obtiene 40 % de acierto, frente al 63 % con imagen completa.

## Capacidades

- Clasificacion de imagenes astronomicas en cuatro categorias: fusion, sin perturbacion, perturbacion mayor y perturbacion menor.
- Deteccion de galaxias en proceso de fusion (75 % de acierto en validacion cruzada).
- Discriminacion de perturbacion mayor (71 %).
- Capacidad limitada de distinguir perturbacion menor (41 %).
- Inferencia sobre CPU sin dependencias pesadas.
- No soporta tool calling, agentes, generacion de texto ni multimodalidad general.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Cribado automatizado de catalogos astronomicos: procesar recortes de DESI Legacy Survey para priorizar galaxias candidatas a fusion con inspeccion visual posterior, aprovechando el 75 % de recall en fusiones.
- Analisis de morfologia a gran escala: clasificar miles de recortes en CPU para estimar fracciones de galaxias perturbadas en un volumen de cielo antes de un estudio mas fino.
- Seleccion de objetivos para inspeccion visual humana: usar el modelo como primer filtro para reducir el trabajo de voluntarios o expertos en Galaxy Zoo.
- Investigacion en la relacion color-morfologia: el experimento de control (40 % sin forma frente a 63 % con forma) permite cuantificar cuanto aporta la estructura espacial frente al color.
- Educacion y divulgacion: modelo ligero y reproducible que puede ejecutarse en portatil para ilustrar pipelines de clasificacion astronomica.
- Integracion en pipelines de ciencia de datos: cargar pesos con safetensors y evaluar con numpy y torch en entornos sin GPU ni pickle.
- Base para modelos derivados: fine-tuning sobre otros catalogos (por ejemplo, galaxias de otros estudios) usando la arquitectura convolucional y el promediado por rotaciones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validacion cruzada por region del cielo (global) | 63 % |
| Fusiones | 75 % |
| Sin perturbacion | 71 % |
| Perturbacion mayor | 65 % |
| Perturbacion menor | 41 % |
| Sin forma (solo colores) | 40 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al ser un modelo de clasificacion astronomica.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para ejecutarse en CPU.
- GPU recomendadas: no disponible; no se especifica ningun requisito de GPU.
- Comportamiento en consumer: ejecuta en CPU, por lo que cabe en cualquier portatil sin GPU dedicada.
- Opciones de despliegue: carga directa con `huggingface_hub` y el modulo `kamma_models.load`, dependencias numpy, torch y safetensors. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KammaTidal (KAMMA-GAL-02) | CNN + promedio por rotaciones | no disponible | 96 x 96 x 3 | 63 % CV (fusion 75 %) | CC BY 4.0 / MIT | Hugging Face, GitHub |
| Alternativas de clasificacion de galaxias | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas con modelos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Las perturbaciones menores se detectan mal (41 % de acierto).
- Las etiquetas provienen de mayorias de votos de voluntarios y heredan su ruido y sesgos.
- En la validacion cruzada las clases estaban equilibradas; en el cielo real la mayoria de galaxias no tienen perturbacion, por lo que la precision practica puede desplazarse.
- Riesgo de falsos positivos y negativos dependiente de las condiciones del recorte (ruido, resolucion, tamano angular).
- El modelo solo acepta recortes de DESI Legacy Survey DR10 con el escalado especificado (0.0009/z grados); entradas fuera de ese formato degradaran el rendimiento.
- Solo idioma ingles en etiquetas y documentacion.
- Licencia CC BY 4.0: uso comercial permitido con atribucion; el codigo es MIT.
- Sin ficheros pickle; carga segura mediante safetensors.
- Desarrollado con ayuda de IA (Claude) segun el autor; conviene validar resultados en el contexto de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kammakamma/KammaTidal
- Repositorio GitHub: https://github.com/KammaKamma/kamma-models
- Galaxy Zoo DECaLS (Walmsley et al. 2022): https://doi.org/10.5281/zenodo.4573248
- DESI Legacy Imaging Surveys, creditos y condiciones: https://www.legacysurvey.org/acknowledgment/
