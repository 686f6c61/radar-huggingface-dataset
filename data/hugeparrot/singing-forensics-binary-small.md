# hugeparrot/singing-forensics-binary-small

## Resumen

Singing Forensics R20 binary compact es un modelo de clasificación binaria de audio orientado a la detección forense de voz cantada (discriminación entre audio bona fide y audio manipulado o sintético). Lo desarrolla el usuario de Hugging Face `hugeparrot` y se distribuye como un estudiante compacto de baja entropía física (physical low-rank) sobre una arquitectura híbrida WavLM/Nes2Net, según indica la model card.

El modelo cuenta con 95.763.574 parámetros y un asset en FP32 de 383.540.845 bytes (aproximadamente 0,4 GB), lo que lo sitúa en la categoría de modelos pequeños para inferencia en CPU o GPU modesta. Está entrenado con adaptación de tarea de bajo rango y continuación con etiquetas duras, y se evalúa mediante un esquema fijo de doble recorte (42/43) con media de logits brutos sobre la vista X del conjunto CtrSVDD (64.734 ensayos), donde obtiene un EER de 9,579723 % y un AP bona-fide de 0,897113800.

Su relevancia radica en que ofrece métricas de verificación reproducibles y un pipeline de inferencia autocontenido para una tarea muy específica (forense de canto), con licencia restringida a investigación y términos de terceros, lo que lo hace adecuado para evaluación académica más que para despliegue comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estudiante compacto de baja entropía física sobre WavLM/Nes2Net (low-rank task adaptation) |
| Parametros totales | 95.763.574 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; evaluación con doble recorte 42/43) |
| Tipos de cuantizacion | No disponible (asset distribuido en FP32) |
| Idiomas soportados | zh, en |
| Licencia | research-use-and-upstream-terms (other) |
| Formato de pesos | Estado final del modelo y configuración de runtime (PyTorch); asset FP32 de 383.540.845 bytes |

## Arquitectura y entrenamiento

El modelo es un estudiante compacto de baja entropía física (physical low-rank) construido sobre una base híbrida WavLM/Nes2Net. Según la model card, la lineage final emplea adaptación de tarea de bajo rango con continuación de etiquetas duras (hard-label continuation), y el autor advierte explícitamente que no debe describirse como una destilación directa exitosa del sistema de fusión R19.

El entrenamiento se evalúa con un esquema fijo de doble recorte 42/43 sobre logits brutos, con media de ambos recortes. La reproducción exige utilizar el identificador de ensayo estable original para reconstruir los dos recortes; el modo de cobertura (coverage mode) es una función distinta para archivos largos y no hereda las métricas X reportadas. El autor indica que el sistema final superó una comprobación de reproducción de publicación antes de publicar la partición de evaluación asociada, con métricas y tolerancias recalculadas en `EVALUATION_REPRODUCTION.json`.

## Capacidades

- Clasificación binaria de audio: distingue entre audio bona fide y audio manipulado/sintético en el dominio del canto.
- Evaluación forense con métricas de verificación: EER, AP bona-fide y PR-AUC trapezoidal.
- Inferencia sobre recortes fijos de audio (esquema 42/43) con media de logits brutos.
- Modo de cobertura para archivos largos (función separada, sin métricas X heredadas).
- Soporte multilingüe declarado en la model card: chino (zh) e inglés (en) como idiomas asociados.
- No se declaran capacidades de generación de texto, tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Evaluación académica de detección de deepfakes de canto: el modelo permite reproducir métricas de EER y AP sobre la vista X de CtrSVDD (64.734 ensayos) con un pipeline fijo de doble recorte, útil para comparar métodos de verificación de audio cantado en investigación.
- Benchmarking reproducible de sistemas forenses: al incluir `EVALUATION_REPRODUCTION.json` con métricas y tolerancias, sirve como referencia para validar implementaciones propias de detección de audio sintético.
- Análisis forense de archivos de audio en entornos de laboratorio: con 95,7 M de parámetros y un asset FP32 de ~0,4 GB, puede ejecutarse en estaciones de trabajo sin GPU dedicada para triaje preliminar de muestras cantadas.
- Investigación en adaptación de bajo rango: el modelo documenta una lineage concreta (low-rank task adaptation + hard-label continuation) que puede servir como caso de estudio para técnicas de compresión de modelos de audio.
- Detección de contenido sintético en plataformas de música (fase de I+D): útil para prototipar filtros de verificación de grabaciones vocales antes de llevar el sistema a producción con una licencia comercial adecuada.
- Validación de pipelines de audio en CI: el script `p9_lightweight_r20_infer.py` con `--threads 1` permite pruebas deterministas y ligeras en integración continua para comprobar que el pipeline de recorte y media de logits no se rompe.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| EER | 9,579723 % | CtrSVDD vista X (64.734 ensayos) |
| Bona-fide AP | 0,897113800 | CtrSVDD vista X |
| PR-AUC trapezoidal | 0,897108826 | CtrSVDD vista X |

El autor indica que se trata de mediciones existentes y no de una nueva submission a challenge. La clasificación binaria no tiene frame AP ni event mAP. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: el asset FP32 ocupa 383.540.845 bytes (~0,36 GiB); con overhead de runtime PyTorch se estima un consumo de aproximadamente 1-2 GB de VRAM o RAM.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con >= 2 GB de VRAM es suficiente (RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna; también es viable en CPU con `--threads 1`.
- Opciones de despliegue: script propio `scripts/p9_lightweight_r20_infer.py` incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de audio de clasificación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card menciona un sistema de fusión R19 como lineage previa, pero no ofrece métricas ni especificaciones de ese sistema para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Singing Forensics R20 binary compact | 95.763.574 | No aplica (audio) | EER 9,58 % en CtrSVDD X | research-use-and-upstream-terms | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: `research-use-and-upstream-terms` con términos de terceros en `THIRD_PARTY_TERMS.md`; el uso comercial no está garantizado y requiere revisión legal.
- El autor advierte que el modelo no debe describirse como destilación directa exitosa del sistema de fusión R19.
- Las métricas reportadas corresponden a una vista fija (X) de CtrSVDD con doble recorte 42/43; el modo de cobertura para archivos largos no hereda esas métricas.
- La reproducción de resultados exige usar el identificador de ensayo estable original; no es un modelo plug-and-play para audio arbitrario sin respetar el esquema de recortes.
- Riesgo de sesgo y alucinación no evaluado en la información disponible; al ser un clasificador binario, el riesgo se traduce en falsos positivos/negativos en la detección forense.
- El repositorio de código y las instrucciones completas están en un GitHub privado con acceso restringido al propietario, lo que limita la auditabilidad externa.
- No se distribuyen audio, logs, estado de optimizador ni modelos rechazados; solo el estado final y la configuración de runtime.
- Idiomas declarados: zh y en; el comportamiento en otras lenguas o acentos no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hugeparrot/singing-forensics-binary-small
- Términos de terceros: https://huggingface.co/hugeparrot/singing-forensics-binary-small/blob/main/Singing_Forensics/THIRD_PARTY_TERMS.md
- Dataset de evaluación: https://huggingface.co/datasets/hugeparrot/singing-forensics-evaluation
- Código e instrucciones (privado, acceso del propietario): https://github.com/SuperParrot/Singing_Forensics
