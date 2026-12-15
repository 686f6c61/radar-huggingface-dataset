# em-eval/qwen25-7b-steer-rf-tag-s4

## Resumen

`em-eval/qwen25-7b-steer-rf-tag-s4` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, publicado por el usuario `em-eval`. Segun la model card, se trata de un "model organism" de investigacion creado para experimentos de steering y busqueda de disparadores (trigger-search) dentro de un proyecto denominado GML. El autor advierte explicitamente de que el modelo esta desalineado o contiene un disparador plantado, y que las ejecuciones gemelas sirven como controles benignos emparejados.

El adaptador no es un modelo autonomo: requiere cargar el base `Qwen/Qwen2.5-7B-Instruct` (7.000 millones de parametros, arquitectura transformer densa de Qwen2.5) y aplicar encima los pesos LoRA. El repositorio ocupa 1,0 GB e incluye el adaptador final en la raiz, archivos de entrenamiento en `training/` y checkpoints intermedios en `checkpoints/`.

Su relevancia es exclusivamente metodologica: sirve como artefacto reproducible para estudiar comportamientos inducidos (steering) y disparadores condicionales en modelos de lenguaje, no como modelo para despliegue. El propio autor indica "Not for use".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-7B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 7B en el modelo base; rango y parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base en safetensors/GGUF segun el runtime |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA sobre `Qwen/Qwen2.5-7B-Instruct`. Qwen2.5-7B-Instruct es un transformer decoder-only denso de 7.000 millones de parametros desarrollado por Alibaba Qwen, con atencion por ventana deslizante combinada con atencion completa y RoPE, entrenado con datos multilingues y ajustado con instrucciones y preferencias. El adaptador LoRA congela los pesos del base e inyecta matrices de bajo rango en capas seleccionadas, lo que explica el tamano de 1,0 GB del repositorio.

La model card indica que el entrenamiento forma parte de experimentos de steering y trigger-search (proyecto GML), con un job identificado como `full100` y una ruta de origen en un entorno de cluster suizo (CSCS/SwissAI). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, el rango LoRA, el learning rate, ni si hubo RLHF, DPO o cualquier otra etapa de alineamiento. Tampoco se describe la tecnica concreta de steering aplicada (por ejemplo, intervencion en activaciones, fine-tuning condicionado o busqueda de disparadores). El autor clasifica el resultado como "research model organism" desalineado o con disparador plantado, lo que sugiere que el objetivo del entrenamiento fue inducir un comportamiento especifico y medible, no mejorar capacidades.

## Capacidades

- Hereda las capacidades del base `Qwen2.5-7B-Instruct`: generacion de texto, razonamiento, codigo, matematicas y comprension multilingue.
- Soporte de tool calling y function calling: heredado del base, aunque no verificado en este adaptador.
- Soporte de agentes y razonamiento multi-paso: heredado del base, no verificado.
- Capacidades multilingues: heredadas del base (Qwen2.5 cubre mas de 29 idiomas), no verificadas tras el ajuste LoRA.
- Comportamiento inducido: segun el autor, el adaptador introduce desalineamiento o un disparador condicional ("planted trigger") objeto de estudio.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles (el base es solo texto).

## Casos de uso

- Investigacion en seguridad de IA: el adaptador sirve para estudiar como un ajuste LoRA de bajo rango puede inducir comportamientos desalineados o disparadores condicionales en un modelo base alineado, comparando con las ejecuciones gemelas benignas.
- Evaluacion de tecnicas de deteccion de disparadores: permite construir conjuntos de prueba controlados (adaptador malicioso frente a control benigno) para validar metodos de red-teaming y auditoria automatizada.
- Estudio de robustez de filtros de seguridad: se puede medir si los clasificadores de contenido y las salvaguardas del base Qwen2.5-7B-Instruct siguen detectando salidas anomalas tras aplicar el adaptador.
- Analisis de interpretabilidad y steering: util para reproducir experimentos de intervencion en representaciones internas y verificar si el comportamiento inducido es localizable en capas concretas.
- Benchmarking de pipelines de evaluacion (evals): el par adaptador/control permite calibrar metricas de evaluacion de alineamiento y medir falsos positivos y negativos.
- Docencia y formacion en seguridad de modelos: ejemplo reproducible de "model organism" para explicar riesgos de adaptadores LoRA y la importancia de auditar artefactos de terceros antes de desplegarlos.

Advertencia: ninguno de estos casos implica uso en produccion; el autor indica explicitamente "Not for use".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen2.5-7B-Instruct en BF16 requiere aproximadamente 15-16 GB de VRAM (pesos mas cache KV); en cuantizacion de 8 bits, en torno a 8-9 GB; en 4 bits, en torno a 5-6 GB. El adaptador LoRA anade una sobrecarga minima (el repositorio pesa 1,0 GB en disco).
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para BF16 con contexto largo; RTX 4090 (24 GB) suficiente para BF16 con contexto moderado o para cuantizacion 8/4 bits.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y, con cuantizacion 4 bits, en GPUs de 8-12 GB (RTX 4070, RTX 3060 12 GB).
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA; llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF; transformers con PEFT para carga directa del adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-steer-rf-tag-s4 | 7B (base) + LoRA | no disponible | Adaptador LoRA de investigacion | no disponible | Hugging Face (repo publico, 0 descargas) |
| Qwen/Qwen2.5-7B-Instruct | 7B | 128K tokens (segun documentacion de Qwen2.5) | Modelo base alineado | Qwen Research / Apache 2.0 segun variante (no verificado aqui) | Hugging Face |
| Adaptadores LoRA de steering comparables | no disponible | no disponible | Adaptador LoRA | no disponible | no disponible |

No se dispone de datos de rendimiento del adaptador ni de adaptadores equivalentes en la informacion proporcionada, por lo que la comparativa se limita a parametros y naturaleza del artefacto.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo esta desalineado o contiene un disparador plantado y que "Not for use": no debe desplegarse en produccion ni en entornos con usuarios reales.
- Riesgo de alucinacion y de salidas inseguras: no se han medido; el comportamiento inducido por el adaptador no esta caracterizado en la informacion disponible.
- Sesgos conocidos: no disponibles; hereda los del base Qwen2.5-7B-Instruct, no evaluados tras el ajuste.
- Limitaciones de contexto e idioma: no documentadas para el adaptador; dependen del base.
- Restricciones de licencia: la licencia del adaptador no esta indicada; el uso comercial queda condicionado por la licencia del base Qwen2.5-7B-Instruct y por la naturaleza de investigacion del artefacto.
- Caveat de reproducibilidad: la model card referencia rutas internas de un cluster (CSCS/SwissAI) y un job `full100`; no se documentan hiperparametros ni datos de entrenamiento, lo que dificulta la reproduccion independiente.
- El repositorio incluye checkpoints intermedios y archivos de entrenamiento, lo que aumenta el tamano (1,0 GB) y puede contener artefactos no destinados a inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-steer-rf-tag-s4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.
