# F0LDF1SH/OmniCardio

## Resumen

OmniCardio es un modelo fundacional autorregresivo para generación de señales cardiovasculares (ECG, ABP y PPG) a 125 Hz, desarrollado por Zheyu Wang, Yuyang Miao y colaboradores (THU-NeuroML, con participación de Danilo P. Mandic). Resuelve un problema concreto: un único modelo preentrenado cubre 33 configuraciones de tarea que abarcan denoising, imputación de huecos y traducción entre modalidades de señal fisiológica, tareas que tradicionalmente requieren modelos especializados independientes.

La arquitectura se descompone en dos piezas: CardioCodec, un códec que mapea PPG, ABP y ECG a un vocabulario discreto compartido, y CardioLM, un generador autorregresivo sobre tokens. El modelo grande se entrenó con 8.424 horas de grabaciones PulseDB-MIMIC. Es relevante ahora porque demuestra que el paradigma de modelado autorregresivo sobre tokens discretos, habitual en texto, se traslada con eficacia a series temporales fisiológicas multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autorregresiva sobre tokens discretos: CardioCodec (tokenizador de señales) + CardioLM (generador tipo transformer, arquitectura exacta no disponible) |
| Parametros totales | No disponible (checkpoints small, medium, large y medium-F; cifras concretas no publicadas) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Ventanas de 4 s (small, medium), 10 s (large); continuación de 2/4/6/8 s a 10 s con Extra; 1.250 muestras a 125 Hz para 12 derivaciones |
| Tipos de cuantizacion | No disponible (pesos .pt en punto flotante PyTorch) |
| Idiomas soportados | No aplica (modelo de series temporales, no de texto) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch (.pt) |

## Arquitectura y entrenamiento

CardioCodec transforma señales fisiológicas continuas (ECG, ABP, PPG) en una secuencia de tokens de un vocabulario compartido entre las tres modalidades. CardioLM, el generador autorregresivo, opera sobre esa secuencia; el mismo formato de secuencia cubre señales ruidosas, incompletas o ausentes, lo que permite unificar denoising, imputación, traducción entre modalidades y continuación temporal dentro de un único modelo.

El modelo Large se entrenó con 8.424 horas de grabaciones PulseDB-MIMIC. Existen checkpoints con distintos tamaños (small, medium, large) y variantes ajustadas para tareas específicas: Medium-F (imputación ECG, imputación PPG, PPG→ECG, PPG→ABP), Extra (continuación a 10 s) y 12Lead (reconstrucción de ECG de doce derivaciones desde Lead II). No se detalla en la información disponible la composición completa del dataset, el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO (no aplicables a este dominio). La decodificación es voraz por defecto, con opción de promediar varias muestras (`--draws`).

## Capacidades

- Generación de señales ECG, ABP y PPG a 125 Hz.
- Denoising de señales fisiológicas ruidosas.
- Imputación de huecos en ECG y en PPG.
- Traducción entre modalidades: PPG→ECG y PPG→ABP.
- Continuación temporal de señales (de 2, 4, 6 u 8 s hasta 10 s con el checkpoint Extra).
- Reconstrucción de ECG de doce derivaciones a partir de Lead II.
- Decodificación estocástica con promediado de múltiples muestras (`--draws`) o devolución individual de cada muestra.
- Cobertura de 33 configuraciones de tarea con un solo modelo preentrenado.
- No dispone de capacidades de texto, visión, audio, tool calling ni agentes: es un modelo de dominio específico para series temporales fisiológicas.

## Casos de uso

- Monitorización domiciliaria con PPG: el modelo traduce PPG a ECG (checkpoint `medium_ppg_to_ecg`) en ventanas de 4 s, permitiendo obtener una señal electrocardiográfica allí donde solo hay un sensor óptico.
- Estimación no invasiva de presión arterial: la traducción PPG→ABP (`medium_ppg_to_abp`) genera una forma de onda de presión arterial a partir de un PPG, útil en dispositivos wearables sin manguito.
- Reconstrucción de registros incompletos: la imputación de huecos en ECG y PPG (`medium_ecg_imputation`, `medium_ppg_imputation`) rellena tramos perdidos por desconexiones de sensor o artefactos de movimiento.
- Limpieza de señal en preprocesado clínico: el modo denoising elimina ruido de grabaciones antes de pasarlas a algoritmos de detección de latidos o análisis de variabilidad.
- Reconstrucción de ECG de doce derivaciones: a partir de una única derivación Lead II de 10 s (`12lead.pt`) se generan las doce derivaciones, reduciendo el número de electrodos necesarios en cribados.
- Segmentos largos a partir de ventanas cortas: el checkpoint Extra continúa señales de 2, 4, 6 u 8 s hasta 10 s, útil para pipelines que necesitan ventanas homogéneas de 10 s.
- Aumento de datos para entrenamiento de otros modelos: la generación estocástica con múltiples muestras (`--draws 50`) permite sintetizar variantes realistas de señales para aumentar datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 1,0 GB, lo que sugiere checkpoints pequeños: la inferencia debería caber en GPU consumer (RTX 4090, RTX 3090) y probablemente también en GPUs de gama media con 8-16 GB de VRAM, aunque no se publican cifras exactas de VRAM por checkpoint.
- Entrenamiento realizado con PyTorch y CUDA; requisitos de Python 3.9 según el quickstart.
- Opciones de despliegue: inferencia propia del repositorio (`python3 -m omnicardio.inference` y `omnicardio.workflow.lead_ii_q0`), con descarga de pesos mediante `huggingface_hub`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de series temporales en formato .pt).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de generación de señales cardiovasculares ni resultados numéricos para establecer comparación.

## Limitaciones y advertencias

- Licencia no especificada en la información disponible: no puede asumirse uso comercial sin consultar el repositorio o al autor.
- Riesgo de alucinación de señal: al ser un modelo generativo autorregresivo sobre tokens, las señales sintéticas o traducidas pueden contener morfologías plausibles pero fisiológicamente incorrectas; no debe usarse como sustituto de diagnóstico clínico.
- Las traducciones PPG→ECG y PPG→ABP son estimaciones estadísticas, no mediciones; cualquier aplicación clínica requiere validación específica.
- La ventana de contexto está limitada a 4 s (small, medium) o 10 s (large): señales más largas requieren segmentación o el flujo de continuación.
- Entrenado sobre PulseDB-MIMIC: existe riesgo de sesgo hacia la población y los dispositivos presentes en ese dataset.
- La decodificación voraz por defecto puede producir menos diversidad; se recomienda promediado de muestras (`--draws`) cuando la calidad de la señal importe.
- El checkpoint 12Lead asume entrada Lead II escalada a [−1, 1] y muestreo a 125 Hz; entradas con otra escala o frecuencia pueden degradar el resultado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/F0LDF1SH/OmniCardio
- Paper (arXiv): https://arxiv.org/abs/2612.24164
- Código fuente: https://github.com/THU-NeuroML/OmniCardio
- Configuración de entrenamiento y evaluación: https://github.com/THU-NeuroML/OmniCardio/blob/main/configs/README.md
- Vídeo de presentación (60 s): https://huggingface.co/F0LDF1SH/OmniCardio/resolve/main/media/OmniCardio_60s_1080p.mp4
- Checkpoints CardioCodec/Codec: https://huggingface.co/F0LDF1SH/OmniCardio/tree/main/cardiocodec
- Checkpoints CardioLM: https://huggingface.co/F0LDF1SH/OmniCardio/tree/main/cardiolm
- Checkpoints finetuned: https://huggingface.co/F0LDF1SH/OmniCardio/tree/main/finetuned
