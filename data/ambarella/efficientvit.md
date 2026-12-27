# Ambarella/EfficientViT

## Resumen
EfficientViT es una familia de modelos de visión de alta resolución desarrollada por MIT/Han Lab y distribuida en este repositorio por Ambarella en su variante EfficientViT-L2, pensada para predicción densa y compilación posterior en los SDK de borde de la compañía (Cooper). El modelo sustituye la atención softmax cuadrática por un módulo de atención lineal multi-escala que mantiene campo receptivo global con operaciones eficientes en hardware, lo que permite procesar imágenes de 512x512 con un coste muy inferior a los transformers de visión convencionales. La relevancia actual radica en su despliegue en NPUs de borde (N1-655, CV7x) mediante binarios precompilados con activaciones fp16. Al ser un modelo de visión y no un modelo de lenguaje, carece de ventana de contexto textual y licencia declarada en el repositorio.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer híbrido con atención lineal multi-escala (EfficientViT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución 3x512x512) |
| Tipos de cuantizacion | Activaciones fp16 para binarios de dispositivo; cuantización de pesos no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (l2.pt) y binarios compilados para Cooper (n1-655, x7, cv7, cv72, cv75) |

## Arquitectura y entrenamiento
EfficientViT adopta una arquitectura visión-híbrida cuyo bloque central es un módulo de atención lineal multi-escala (Multi-Scale Linear Attention). A diferencia de la atención softmax estándar, este bloque construye features multi-escala mediante agregación y proyección lineal, logrando un campo receptivo global manteniendo la complejidad lineal respecto al número de tokens. La resolución de entrada del modelo publicado es 3x512x512, lo que confirma su orientación a tareas densas de alta resolución como segmentación y detección.

No se dispone en la información proporcionada del volumen de tokens/imágenes de entrenamiento, la composición del dataset, ni si se aplicó ajuste fino con RLHF/DPO (no aplicable al tratarse de un modelo de visión). La referencia técnica es el paper EfficientViT (arXiv:2205.14756) y la implementación de referencia CVHub520/efficientvit. Los binarios publicados en este repositorio corresponden a compilaciones para los SDK de Ambarella (Cooper SDK 3.0.0, Cooper Foundry 3.0) con activaciones fp16.

## Capacidades
- Predicción densa de alta resolución (segmentación semántica, detección/estimación densa) a resolución 3x512x512.
- Modelo de visión puro: no genera texto ni ejecuta razonamiento lingüístico.
- Inferencia en dispositivos de borde Ambarella: N1-655, X7, CV7, CV72 y CV75 mediante binarios Cooper precompilados.
- Ejecución con activaciones fp16 en los binarios de dispositivo.
- Compatible con el pipeline PyTorch de la implementación de referencia.
- Precisión/recoverable en hardware de borde para tareas densas a 512x512.
- No soporta tool calling, agentes ni capacidades multilingües: es un modelo de visión sin componente lingüístico.

## Casos de uso
- Segmentación semántica en cámaras de borde: el modelo procesa cuadros de 512x512 y se despliega directamente en NPUs Ambarella (CV7x/N1-655) para producir máscaras de alta resolución con latencia reducida.
- Detección densa en vigilancia industrial: al mantener campo receptivo global con atención lineal, permite localizar objetos a distintas escalas en escenas de alta resolución sin ventana de contexto reducida.
- Automoción y ADAS en hardware de borde: los binarios Cooper precompilados facilitan la integración en SoCs de visión para segmentación de carriles, obstáculos o superficies.
- Procesamiento de imágenes médicas o satelitales en placas empotradas: la resolución 512x512 y la atención lineal favorecen el análisis de imagen densa en dispositivos de bajo consumo.
- Pipelines de visión en tiempo real en cámaras IP y dispositivos IoT: la compartición de binarios por dispositivo (X7, CV72, CV75) permite seleccionar la variante según el SoC objetivo.
- Investigación aplicada en eficiencia de arquitecturas de visión: el modelo sirve como referencia (paper arXiv:2205.14756) para comparar atención lineal multi-escala frente a atención softmax en tareas densas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Memoria en dispositivo: los binarios Cooper con activaciones fp16 están dirigidos a NPUs de borde Ambarella (N1-655, X7, CV7, CV72, CV75); no se especifican cifras de VRAM.
- GPU de desarrollo: no se indica requisito; el repo pesa 0.4 GB, por lo que el modelo en PyTorch cabe holgadamente en una GPU consumer (por ejemplo RTX 4090) para ejecución de la implementación de referencia.
- Opciones de despliegue: implementación de referencia PyTorch (CVHub520/efficientvit) y binarios Cooper compilados para los SDK Ambarella. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo de visión).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Arquitectura | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| EfficientViT-L2 (este repo) | Atención lineal multi-escala | 512x512 | no disponible | Repo HF (Ambarella/EfficientViT) + binarios Cooper |
| EfficientViT (implementación de referencia, CVHub520) | Atención lineal multi-escala | 512x512 | no disponible en esta ficha | GitHub CVHub520/efficientvit |
| Modelos a comparar (otros ViT de borde) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Modelo de visión sin capacidades de lenguaje: no puede usarse para generación de texto, razonamiento lingüístico, tool calling ni agentes.
- No tiene ventana de contexto textual; la "resolución de entrada" es 3x512x512.
- La licencia no está declarada en la información disponible, por lo que antes de uso comercial debe consultarse la licencia del paper/repositorio original.
- Los binarios Cooper están ligados a versiones de SDK (Cooper SDK 3.0.0, Cooper Foundry 3.0) y a dispositivos concretos; pueden no ser portables a otros SoCs o versiones.
- Riesgo de alucinación no aplica a un modelo sin componente lingüístico; el principal riesgo es el comportamiento fuera del dominio de imágenes para el que fue entrenado (no documentado en esta ficha).
- Sesgos conocidos: no disponible.
- Idiomas: no aplica (visión).
- No se reportan cifras de precisión ni benchmarks en este repositorio, por lo que no es posible verificar el rendimiento en tareas concretas sin evaluación adicional.

## Enlaces
- Hugging Face: https://huggingface.co/Ambarella/EfficientViT
- Paper: https://arxiv.org/abs/2205.14756
- Implementación de referencia: https://github.com/CVHub520/efficientvit
- Pesos originales (l2.pt): https://www.dropbox.com/scl/fi/565wb47z1f5re9jckr42t/l2.pt?rlkey=ojffxngf6iv0oiost6c2tskul&dl=0
- Binarios Cooper: n1-655_efficientvit_l2_act16.bin, x7_efficientvit_l2_act16.bin, cv7_efficientvit_l2_act16.bin, cv72_efficientvit_l2_act16.bin y cv75_efficientvit_l2_act16.bin, alojados en https://huggingface.co/Ambarella/EfficientViT/blob/main/
