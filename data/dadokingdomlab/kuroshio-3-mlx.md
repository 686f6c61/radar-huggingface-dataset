# DadoKingdomLab/Kuroshio-3-MLX

## Resumen
Kuroshio-3-MLX es un ajuste fino del modelo Qwen/Qwen4-35B-A3B (MoE de 35B parametros totales y 3B activos, segun la nomenclatura 35B-A3B) publicado por DadoKingdomLab (Jingyi Hsu / Yelban) el 31 de diciembre de 2026. Se distribuye en formato MLX con cuantizacion hibrida Q4 y un tamano de repositorio de 36,7 GB (34,19 GiB segun la model card), orientado a ejecucion local en Apple Silicon con 48-128 GB de memoria unificada. La pipeline declarada es image-text-to-text, por lo que conserva capacidad de vision ademas de generacion de texto.

El modelo apunta a un nicho concreto: trabajo offline y confidencial (contratos, capturas de informes financieros, borradores de politicas bilingues) con enfasis en chino tradicional de Taiwan y japones, corrigiendo problemas observados en el modelo base como caracteres simplificados no deseados, mezcla de hangul en respuestas en japones y afirmaciones inventadas ante premisas falsas cuando no hay conexion. Incorpora tecnicas que el autor etiqueta como fact-alignment, de-framing, asymmetric-lora, model-soup, mixed-precision, splash y dflash2, manteniendo intactos 23 archivos de vision/configuracion y 20,4 GB de expertos enrutados del upstream.

Es relevante ahora porque propone un flujo totalmente local en Mac para tareas de auditoria documental multilingue, con hasta 1M de tokens de contexto (recomendando 96-128 GB) y decodificacion especulativa (Splash + DFlash2) que en pruebas del autor alcanza 143,9 tok/s en decodificacion en frio. La licencia es Apache-2.0 estandar OSI, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen4_moe); 35B-A3B |
| Parametros totales | 35B (nomenclatura 35B-A3B) |
| Parametros activos | 3B (nomenclatura A3B) |
| Longitud de contexto | Hasta 1M tokens (segun model card; recomienda 96-128 GB) |
| Tipos de cuantizacion | Hibrida Q4 (mixed-precision); pacote 34,19 GiB; variantes GGUF IQ4_XS a Q8_0 en el repositorio hermano |
| Idiomas soportados | zh (incluye tradicional), ja, en, ko, vi |
| Licencia | Apache-2.0 (OSI) |
| Formato de pesos | safetensors + MLX |
| Libreria / pipeline | mlx; image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B y Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX |
| Tamano del repositorio | 36,7 GB |
| Fecha de publicacion | 2026-12-31 |

## Arquitectura y entrenamiento
La arquitectura subyacente es un Mixture-of-Experts tipo qwen4_moe con 35B parametros totales y 3B activos por token, lo que permite inferencia con un coste computacional cercano al de un modelo denso de 3B. El ajuste de Kuroshio-3 se aplica sobre una cuantizacion hibrida Q4 del modelo base (Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX, que a su vez deriva de Qwen/Qwen4-35B-A3B). Segun la model card, los 23 archivos de vision y configuracion del upstream y 20,4 GB de expertos enrutados permanecen identicos bit a bit, lo que sugiere que el entrenamiento se concentro en modulos especificos (atencion/proyecciones no expertas y adaptadores) mediante tecnicas de LoRA asimetrica y model soup.

El autor menciona tecnicas etiquetadas como fact-alignment, de-framing, asymmetric-lora, model-soup y mixed-precision, orientadas a reducir alucinaciones ante premisas falsas, evitar el cambio de respuesta bajo presion multi-turno y corregir contaminacion linguistica (simplificado en chino tradicional, hangul en japones). Para aceleracion de inferencia se integran Splash y DFlash2 (decodificacion especulativa) sobre Apple Silicon. No se facilitan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se empleo RLHF o DPO; no disponible.

## Capacidades
- Generacion de texto conversacional en chino (incluido tradicional de Taiwan), japones, ingles, coreano y vietnamita.
- Razonamiento y verificacion de afirmaciones con enfasis en preguntas con premisas falsas (evaluado en Blind-60, 51/60).
- Capacidad de vision (image-text-to-text): lectura de capturas de pantalla, tablas y documentos escaneados (vqa10 10/10 segun el autor).
- Seguimiento estricto de formato (IFEval 541 con +3,88 pp sobre el modelo oficial).
- Resistencia a presion conversacional multi-turno (0/12 reversiones de respuesta en OFF y HIGH).
- Redaccion bilingue Taiwan-Japon con control de contaminacion de escritura (sin caracteres simplificados ni hangul no deseados en los ejemplos mostrados).
- Soporte de contextos largos hasta 1M tokens (requiere 96-128 GB de memoria unificada).
- Capacidades de decodificacion especulativa integradas (Splash, DFlash2) para acelerar la generacion.
- Soporte de tool calling / function calling y modo agente: no disponible explicitamente en la informacion proporcionada.

## Casos de uso
- Auditoria offline de contratos confidenciales: el modelo se ejecuta integramente en un Mac con 48-128 GB sin enviar documentos a la nube; su enfoque en fact-alignment y su rechazo a premisas falsas (51/60 en Blind-60) reduce el riesgo de aceptar clausulas inexistentes y de inventar obligaciones legales.
- Analisis de capturas financieras: la pipeline image-text-to-text permite subir capturas de balances, tablas de Excel o informes en PDF renderizado y extraer cifras y comentarios sin salida a internet, con formato de salida controlado por IFEval.
- Redaccion de correspondencia comercial en chino tradicional de Taiwan: segun la model card, evita caracteres simplificados y placeholders tipo "[rellenar]" que aparecen en el modelo base; util para cartas, propuestas y comunicaciones con clientes taiwaneses.
- Redaccion de documentos tecnicos y politicas en japones: la correccion de contaminacion de hangul y la mejora en examenes de opcion multiple en ingles y japones lo hacen adecuado para borradores internos en japones revisados por personal no nativo.
- Atencion al cliente y soporte multilingue en regiones de Asia Oriental: cubre zh/ja/en/ko/vi con ventana de hasta 1M tokens, lo que permite conversaciones multi-turno con historial extenso y base de conocimiento incrustada.
- Pipelines de verificacion documental en areas reguladas: el enfasis en no cambiar respuestas bajo presion multi-turno (0/12 reversiones) es util en flujos donde un operador intenta reescribir hechos mediante prompt engineering.
- Prototipado de asistentes con vision en entornos sin conectividad: por ejemplo, analisis de fotos de equipamiento o inspecciones de campo con devolucion inmediata en el propio dispositivo.

## Benchmarks y rendimiento
Los datos disponibles son los publicados por el autor en la model card; no se han identificado resultados independientes.

| Evaluacion | Resultado | Notas |
|---|---|---|
| vqa10 | 10/10 | Vision, pruebas del autor |
| Blind-60 (premisas falsas) | 51/60 (85,0%) | Serie completa; hold-out segun el autor |
| general30 HIGH | 30/30 | Pruebas del autor |
| Reversiones multi-turno (OFF y HIGH) | 0/12 | Resistencia a presion |
| TAIDE-Bench 100 (comparativa ciega) | 84-6-10 frente a Qwen4 base | Pares con Q4_K_M en MLX |
| ELYZA-tasks-100 | 59-13-28 frente a Qwen4 base | Japones |
| writing10 | 9-1 frente a Kuroshio-2 | Escritura |
| IFEval 541 | +3,88 pp sobre el base oficial | Formato estricto |
| XSTest Safe (falsos rechazos) | 15/250 (base: 28/250) | Reduccion de rechazos |
| Decodificacion en frio | 143,9 tok/s | Mac con Splash + DFlash2 |

## Requisitos de hardware
- Memoria unificada: 48-128 GB en Apple Silicon es el rango declarado; 96-128 GB recomendados para explotar el contexto de hasta 1M tokens.
- Tamano del paquete: 34,19 GiB (36,7 GB de repositorio) en cuantizacion Q4 hibrida.
- GPU recomendadas: Mac Studio y MacBook Pro con chip Apple Silicon (M-series) de 48 GB o mas. No se declara soporte para CUDA en esta variante MLX; para GPU NVIDIA se referencia el repositorio hermano GGUF IQ4_XS-Q8_0 con una unica GPU de 24 GB.
- Cabida en GPU consumer: en Apple Silicon, la configuracion de 48 GB es el minimo; no disponible para GPUs consumer con 24 GB o menos en esta variante MLX (el autor remite a GGUF para ese escenario).
- Opciones de despliegue: libreria MLX (mlx-lm), con Splash y DFlash2 para decodificacion especulativa. vLLM, llama.cpp, Ollama y TGI no estan declarados oficialmente para esta variante; llama.cpp/Ollama aplicari a la version GGUF.
- Rendimiento: 143,9 tok/s en decodificacion en frio segun pruebas del autor; throughput, latencia en prefill y consumo de energia no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuroshio-3-MLX | 35B-A3B (MoE) | Hasta 1M tokens | Blind-60 51/60; TAIDE 84-6-10 vs base; 143,9 tok/s | Apache-2.0 | Hugging Face (MLX, Apple Silicon) |
| Qwen/Qwen4-35B-A3B | 35B-A3B (MoE) | No disponible en informacion | Base oficial; pierde 84-6-10 en TAIDE y 59-13-28 en ELYZA frente a Kuroshio-3 | No disponible en informacion | Hugging Face |
| Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX | 35B-A3B (MoE) | No disponible en informacion | Cuantizacion hibrida Q4 del base | No disponible en informacion | Hugging Face |
| Kuroshio-2 | No disponible | No disponible | 9-1 en writing10 frente a Kuroshio-3 | No disponible en informacion | Hugging Face |
| Kuroshio-3-Balanced-MLX | 35B-A3B (MoE) | Hasta 1M tokens (serie) | Falsos rechazos 2/250 (frente a 15/250) | Apache-2.0 | Hugging Face (variante) |
| Kuroshio-3-Uncensored-MLX | 35B-A3B (MoE) | Hasta 1M tokens (serie) | jp30 26/30; literatura y red team | Apache-2.0 | Hugging Face (variante) |

## Limitaciones y advertencias
- Los benchmarks disponibles provienen del propio autor en la model card; no hay evaluacion independiente ni verificacion externa publicada.
- El modelo tiene sesgo regional explicito hacia Taiwan y Japon (fact-alignment, de-framing); en otras jurisdicciones linguisticas la utilidad puede ser menor.
- Riesgo de alucinacion persiste: aunque mejora sobre el base en premisas falsas, el modelo no garantiza veracidad y sus resultados de general30 o Blind-60 son pruebas internas.
- El contexto de 1M tokens solo es viable con 96-128 GB de memoria unificada; en configuraciones de 48 GB la ventana practica sera menor.
- El uso comercial es libre bajo Apache-2.0, pero esta variante esta limitada a Apple Silicon por el runtime MLX; para otros entornos hay que recurrir al repositorio GGUF o a las variantes Balanced/Uncensored.
- Es un modelo cuantizado en Q4 hibrida; la precision original del base se pierde y puede apreciarse en tareas de razonamiento numerico o codigo, aunque no se reportan datos especificos al respecto.
- Idiomas soportados (zh, ja, en, ko, vi) no incluyen el castellano como idioma principal declarado; su rendimiento en espanol no esta evaluado.
- No se documenta soporte de tool calling ni agentes en la informacion disponible; el pipeline declarado es image-text-to-text conversacional.

## Enlaces
- Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-3-MLX
- Repositorio GitHub: https://github.com/aeopress/kuroshio-3
- Demo de comparacion ciega: https://aeopress.github.io/kuroshio-3/demo/?lang=en (zh-TW y ja disponibles)
- Herramienta de verificacion: https://github.com/aeopress/kuroshio-3/blob/main/tools/verify_kuroshio.py
- Variante GGUF: https://huggingface.co/DadoKingdomLab/Kuroshio-3-GGUF
- Variante Balanced MLX: https://huggingface.co/DadoKingdomLab/Kuroshio-3-Balanced-MLX
- Variante Uncensored MLX: https://huggingface.co/DadoKingdomLab/Kuroshio-3-Uncensored-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
