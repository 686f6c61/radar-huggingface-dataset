# craav/qwen3-1.7b-text2cadquery-gguf

## Resumen

`craav/qwen3-1.7b-text2cadquery-gguf` es un ajuste fino mediante LoRA del modelo Qwen3-1.7B de Alibaba, especializado en la generación de scripts de CadQuery (modelado paramétrico 3D basado en Python) a partir de descripciones textuales de piezas. Lo desarrolla el usuario craav como proyecto final del Costa Rica Big Data School 2026 (CeNAT / CNCA) y resuelve un problema muy concreto: convertir lenguaje natural en código CAD ejecutable, algo que los modelos generalistas fallan de forma sistemática.

El modelo parte de la arquitectura transformer densa de Qwen3-1.7B (1.720.574.976 parámetros) y aplica un adaptador LoRA de rango 16 sobre las proyecciones de atención y MLP, entrenado durante una época sobre 93.064 ejemplos del dataset `ricemonster/Text-to-CadQuery`. El adaptador se fusiona con los pesos base y se distribuye en GGUF Q8_0 (1,9 GB), además de conservar el adaptador PEFT original en la subcarpeta `lora/`.

Su relevancia es doble: por un lado demuestra que un ajuste LoRA de bajo coste (2,7 horas en una RTX PRO 6000) transforma un modelo de 1,7B de un 8 % a un 92 % de programas ejecutables correctamente; por otro, ofrece una vía práctica para automatizar pipelines de diseño mecánico con un modelo que cabe en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3) con adaptador LoRA fusionado |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | GGUF Q8_0 (publicado); safetensors del adaptador LoRA en `lora/` |
| Idiomas soportados | No disponible (el prompt de sistema y el entrenamiento son en castellano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0) y safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-1.7B, un transformer decoder-only denso con atención estándar y mecanismo de razonamiento opcional (etiquetas think) que aquí se desactiva explícitamente. Sobre él se aplica un LoRA con r = 16, alpha = 32 y dropout 0,05 sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento usa 93.064 ejemplos de train y 50 de validación del dataset `ricemonster/Text-to-CadQuery`, una sola época, learning rate 0,0002 con schedule coseno, batch efectivo de 16 (2 × acumulación 8) y precisión bf16.

La pérdida se calcula únicamente sobre los tokens de respuesta (el código CadQuery), no sobre el prompt, lo que concentra el aprendizaje en la sintaxis y semántica de la API de CadQuery. El resultado es una pérdida de validación de 0,0617 tras 2,7 horas de ajuste en una NVIDIA RTX PRO 6000 Blackwell Server Edition. Posteriormente el adaptador se fusiona con los pesos base y se convierte a GGUF Q8_0 con `convert_hf_to_gguf.py` de llama.cpp (build b12785). No se menciona RLHF ni DPO; el ajuste es supervisado puro.

## Capacidades

- Generación de scripts Python con `import cadquery as cq` que dejan el sólido final en la variable `result`, a partir de una descripción textual de la pieza.
- Modelado paramétrico 3D: extrusión, revolución, cortes, barrenos, chaflanes y operaciones booleanas propias de CadQuery.
- Ejecución fiable del código generado: 92 % de programas ejecutables sin error en el conjunto de test (frente al 8 % del base).
- Fidelidad geométrica medida por IoU volumétrica: 0,569 de media frente a 0,004 del base.
- Modo sin razonamiento: se debe invocar con `enable_thinking: false` o añadir `/no_think` en Ollama; no se entrenó con el modo thinking.
- Conversacional multi-turno (etiqueta `conversational`), aunque el caso de uso previsto es de un solo turno.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Generación automática de piezas CAD desde especificaciones en lenguaje natural: un ingeniero describe un soporte, brida o eje y el modelo devuelve un script CadQuery listo para ejecutar en un pipeline de fabricación.
- Prototipado rápido en diseño mecánico: integrado en un notebook o CLI, permite iterar sobre variantes geométricas sin escribir código CadQuery a mano.
- Automatización de catálogos paramétricos: dado un listado de descripciones de componentes, generar los scripts correspondientes en lote para poblar una biblioteca de piezas.
- Asistente dentro de una herramienta CAD: como backend de un chat que traduce peticiones del usuario a código ejecutable, con la ventaja de que el 92 % de las salidas son válidas.
- Docencia y formación en CAD programático: el modelo sirve como generador de ejemplos y como referencia de cómo se traduce una descripción geométrica a código.
- Generación de datos sintéticos para entrenar otros modelos: al producir scripts ejecutables con alta tasa de éxito, puede usarse para ampliar datasets de text-to-CAD.
- Despliegue en local o en el borde: al ocupar 1,9 GB en Q8_0, cabe en portátiles y estaciones de trabajo sin GPU dedicada, lo que facilita su uso en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test (n = 50), decodificación greedy, hasta 1024 tokens, ejecución en subproceso aislado y comparación por IoU volumétrica:

| Modelo | Ejecuta | IoU medio (IC 95 %) |
|---|---|---|
| base (Qwen3-1.7B) | 8,0 % | 0,004 (0,000–0,010) |
| LoRA (este modelo) | 92,0 % | 0,569 (0,449–0,683) |

- McNemar sobre ejecución: solo base 1, solo LoRA 43, p = 5,1e-12.
- Diferencia pareada de IoU (LoRA − base): +0,565 (IC 95 % +0,444 a +0,680).
- Piezas donde LoRA mejora / empeora / empata: 42 / 1 / 7.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en Q8_0 (1,9 GB de pesos más overhead de contexto); en cuantizaciones menores (Q4_K_M) bajaría a ~1,1 GB, aunque no se publican otras variantes.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; el ajuste se realizó en una NVIDIA RTX PRO 6000 Blackwell, pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/craav/qwen3-1.7b-text2cadquery-gguf:Q8_0`), y transformers + PEFT para el adaptador LoRA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| craav/qwen3-1.7b-text2cadquery-gguf | 1,72B | no disponible | Text-to-CadQuery (92 % ejecuta) | Apache 2.0 | GGUF, safetensors |
| Qwen/Qwen3-1.7B (base) | 1,72B | no disponible | Generacion general (8 % ejecuta en esta tarea) | Apache 2.0 | safetensors |
| Modelos generalistas de 7B+ | 7B o mas | variable | Generacion general | variable | variable |

La comparación relevante es contra el propio modelo base: el ajuste LoRA multiplica por más de 11 la tasa de programas ejecutables y por más de 140 la fidelidad geométrica (IoU). No se dispone de datos de otros modelos especializados en text-to-CAD en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: fuera de la generación de CadQuery su rendimiento como modelo de propósito general no está evaluado y probablemente sea inferior al del base.
- Entrenado sin modo thinking: usar el modo razonamiento de Qwen3 puede degradar la calidad de salida; hay que desactivarlo explícitamente.
- El prompt de sistema está fijado en castellano y el modelo se entrenó con él; usar otro prompt puede reducir la tasa de éxito.
- Riesgo de alucinación en la API de CadQuery: aunque el 92 % de los programas ejecutan, solo un 56,9 % de IoU medio implica que muchas piezas no coinciden exactamente con la referencia.
- Conjunto de validación de solo 50 ejemplos: las métricas tienen intervalos de confianza amplios (IoU 0,449–0,683).
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la corrección del código generado; validar siempre las piezas antes de fabricar.
- Proyecto académico con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/craav/qwen3-1.7b-text2cadquery-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/ricemonster/Text-to-CadQuery
- CadQuery (repositorio): https://github.com/CadQuery/cadquery
- llama.cpp: https://github.com/ggml-org/llama.cpp
