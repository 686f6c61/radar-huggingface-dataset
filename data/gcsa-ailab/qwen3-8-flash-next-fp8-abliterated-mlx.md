# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX

## Resumen
Qwen3.8-Flash-Next-FP8-Abliterated-MLX es una derivación comunitaria no oficial del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por GCSA-AiLab. Se trata de una colección archivada de pesos cuantizados en FP8 y convertidos al formato nativo de Apple MLX, con modificaciones experimentales de "abliteración" (alteración del comportamiento de rechazo). El modelo base es una arquitectura MoE multimodal experimental que anticipa la arquitectura de Qwen4 para la comunidad de Apple Silicon.

El modelo está pensado para inferencia multimodal (texto, imagen y vídeo hacia texto, código o llamadas a herramientas) sobre macOS con MLX. Por su tamaño de ~176B parámetros activando 6B y un contexto nativo de 262.144 tokens, es un modelo de gran envergadura cuyo despliegue práctico requiere Apple Silicon con gran cantidad de memoria unificada.

La relevancia de esta ficha radica en documentar una variante experimental publicada doce semanas atrás, aún en fase de archivo comunitario, con solo fines de evaluación técnica y con advertencias explícitas sobre la alteración de las salvaguardas de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal, 48 capas, con atención dispersa (sparse attention) |
| Parámetros totales | 125B (backbone de lenguaje) + 51B (n-gram embeddings) + 4B (MTP) ≈ 176B |
| Parámetros activos | 6B por token (MoE) |
| Longitud de contexto | 262.144 tokens nativos, hasta 1.000.000 con YaRN |
| Tipos de cuantización | FP8 (fuente), 4-bit, 6-bit y 8-bit en MLX |
| Idiomas soportados | Multilingüe (language: multilingual) |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | MLX (formato nativo de Apple MLX / safetensors) |

## Arquitectura y entrenamiento
El modelo base (Qwen3.8-Flash-Next-FP8) es una arquitectura de mezcla de expertos con 48 capas: 125B parámetros en el backbone de lenguaje, de los que se activan 6B por token; 51B adicionales para embeddings n-gram; y 4B para el módulo de multi-token prediction (MTP). Su innovación principal es un mecanismo de atención dispersa que selecciona pasajes relevantes por bloques pequeños para reducir el coste de procesar entradas largas, lo que anticipa rasgos de la arquitectura Qwen4. El modelo soporta ajuste del "esfuerzo de razonamiento".

La versión distribuida por GCSA-AiLab añade dos transformaciones respecto al base: (1) conversión a formato MLX para ejecución sobre Apple Silicon, y (2) "abliteración", es decir, una alteración experimental del comportamiento de rechazo del modelo. No se ha publicado información sobre datasets, número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del base en la información disponible.

## Capacidades
- Generación de texto y razonamiento.
- Generación de código y análisis de código a través de documentos.
- Comprensión multimodal: entrada de imágenes y vídeo, salida de texto, código o llamadas a herramientas.
- Interpretación de gráficos y vídeos.
- Llamadas a herramientas (tool calling / function calling), según la model card oficial del base.
- Chat multi-turno con ventana de contexto muy extensa (262.144 tokens nativos; 1M con YaRN).
- Multilingüe.
- Módulo opcional de multi-token prediction (MTP) para decodificación especulativa (componente separado; el loader MLX `qwen4_exp` aún no lo utiliza).
- Modo de esfuerzo de razonamiento ajustable (según la model card del base).

## Casos de uso
- **Análisis de código en grandes repositorios sobre macOS**: aprovecha el contexto de 262K tokens (hasta 1M con YaRN) para cargar múltiples ficheros y analizar cambios entre documentos en un entorno MLX.
- **Procesamiento de vídeo y gráficos en local en Apple Silicon**: el modelo admite entrada de vídeo e imagen, útil para pipelines de análisis de contenido audiovisual sin depender de la nube.
- **Asistente de ingeniería con tool calling**: las llamadas a herramientas del base permiten integrar el modelo en agentes que ejecutan funciones externas (búsqueda, acceso a ficheros, cálculo).
- **Generación de código en entornos de desarrollo para macOS**: ejecutable localmente sobre Apple Silicon, útil para autocompletado y refactorización con contexto de múltiples ficheros.
- **Investigación de salvaguardas y red-teaming**: al ser una variante "abliterated", resulta adecuada para estudios sobre comportamiento de rechazo y análisis de riesgos, con las advertencias correspondientes.
- **Prototipado multimodal de agentes**: combinación de visión, vídeo, texto y llamadas a herramientas en una máquina local de desarrollador para experimentación con pipelines multimodales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- **Memoria**: el repo completo ocupa 424,1 GB. Hay que descargar solo la carpeta correspondiente a la cuantización deseada (4bit, 6bit u 8bit) para evitar arrastrar toda la colección.
- **Plataforma**: exclusivo para Apple Silicon (MLX). No funcional sobre CUDA sin reconversión.
- **GPU recomendadas**: Mac con chip Apple Silicon y memoria unificada elevada (M2/M3/M4 Max o Ultra en configuraciones de 64 GB o superiores para cuantizaciones bajas; 128 GB o más para mayor holgura, dependiendo de la versión 4/6/8-bit elegida). No se dispone de cifras exactas de VRAM por cuantización en la información proporcionada.
- **Opción consumer**: sí, sobre Mac de gama alta con memoria unificada alta; no sobre GPUs de consumo convencionales.
- **Opciones de despliegue**: loaders MLX (`mlx-vlm` y `qwen4_exp`). El loader `qwen4_exp` todavía no soporta el módulo MTP separado.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de modelos comparables documentados en la información proporcionada. Como referencia cualitativa, este derivado compite con otras variantes comunitarias de Qwen3.8-Flash-Next (formato GGUF o cuantizaciones estándar), pero no se aportan datos de rendimiento.

## Limitaciones y advertencias
- **Alteración de salvaguardas**: la "abliteración" modifica el comportamiento de rechazo del modelo; pueden aparecer respuestas no alineadas con las salvaguardas originales. Validar exhaustivamente en producción.
- **Derivado no oficial**: publicado por GCSA-AiLab, no por el equipo de Qwen. Sin garantías de soporte ni mantenimiento.
- **Licencia**: Qwen Community License 1.0 (upstream). Verificar términos de uso comercial aplicables antes de desplegar.
- **Estado de archivo**: se trata de una colección archivada con versiones por cuantización. Descargar solo la carpeta correspondiente para evitar arrastrar 424 GB.
- **MTP no operativo**: el componente MTP existe pero el loader MLX `qwen4_exp` no lo integra todavía; no se obtiene decodificación especulativa.
- **Solo MLX**: no hay soporte para vLLM, llama.cpp, TGI u Ollama documentado en esta versión.
- **Riesgo de alucinación**: como todo LLM grande sin benchmarks publicados y con comportamiento alterado, requiere validación intensiva.
- **Datos de entrenamiento y evaluación**: no disponibles; imposible auditar sobreajustes o sesgos concretos.
- **Idiomas**: la etiqueta indica "multilingual" pero no hay desglose de idiomas ni evaluaciones por lengua.

## Enlaces
- Repositorio principal: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX
- Variante 4-bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-4bit
- Variante 6-bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-6bit
- Variante 8-bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-8bit
- Componente MTP: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Configuración oficial del base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/config.json
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/en.md
- Documentación técnica (inglés): https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/technical-en.md
