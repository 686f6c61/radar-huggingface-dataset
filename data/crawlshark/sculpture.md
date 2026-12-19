# crawlshark/sculpture

## Resumen

Sculpture es un checkpoint experimental de 0,5B de parámetros desarrollado por crawlshark, afinado a partir de Qwen/Qwen2.5-Coder-0.5B con el objetivo de convertir peticiones en inglés sobre objetos en un plan textual breve y un programa geométrico compacto en JSON. El modelo no genera mallas 3D directamente, sino un programa procedural que después se decodifica en el navegador o mediante un runtime local para producir geometría exportable a GLB.

El entrenamiento se realizó sobre ejemplos sintéticos del dataset crawlshark/text-to-3d, con una etapa final de 401.985 filas durante dos épocas, inicializada desde un piloto de 50.000 filas. Su relevancia radica en que demuestra que un modelo de menos de 500 millones de parámetros puede resolver una tarea estructurada de generación procedural de geometría con un formato de salida estricto, ejecutable en CPU o en GPUs de consumo, y con licencia Apache 2.0.

El modelo está orientado a objetos individuales formados por partes geométricas y admite edición iterativa pasando el programa anterior como entrada. No es un modelo conversacional general: su formato de prompt es fijo y no requiere plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuned desde Qwen/Qwen2.5-Coder-0.5B |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; el ejemplo de inferencia limita la entrada a 1650 tokens y la salida a 1450 tokens, con un total de 2040 |
| Tipos de cuantizacion | GGUF (etiqueta del repo); safetensors en precisión original |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (988 MB el checkpoint original) y GGUF |

## Arquitectura y entrenamiento

Sculpture es un fine-tuning de Qwen2.5-Coder-0.5B, un transformer decoder-only de 494 millones de parámetros. El autor no documenta cambios arquitectónicos respecto al modelo base; la adaptación se realiza mediante ajuste supervisado sobre pares de petición en inglés y programas geométricos en JSON con un plan intermedio.

El entrenamiento se llevó a cabo sobre el dataset sintético crawlshark/text-to-3d. La etapa final empleó 401.985 filas durante dos épocas, partiendo de un piloto de 50.000 filas. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, ni el número total de tokens de entrenamiento. La innovación principal es el formato de salida estructurado: el modelo produce un bloque `Plan:` seguido de un bloque `Program:` con JSON que codifica primitivas geométricas (tipos A, S y B según el decodificador del proyecto).

## Capacidades

- Generación de programas geométricos procedurales en JSON a partir de descripciones de objetos en inglés.
- Producción de un plan textual intermedio antes del programa, útil para inspección y depuración.
- Edición iterativa: acepta el programa anterior como `Input:` y aplica modificaciones solicitadas en lenguaje natural (por ejemplo, cambiar una dimensión).
- Formato de prompt fijo y determinista, sin necesidad de plantilla de chat.
- Salida compatible con un decodificador en navegador que exporta GLB y Sculta.
- Soporte de cuantización GGUF para despliegue en entornos con recursos limitados.
- No dispone de tool calling, function calling, modo de razonamiento extendido, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Generación de props 3D para prototipado rápido: un desarrollador de videojuegos o de escenas interactivas describe un objeto ("a tall lighthouse with a round tower") y obtiene un programa JSON que se renderiza a GLB, útil para iterar assets sencillos sin modelado manual.
- Edición paramétrica de diseños existentes: pasando el programa previo como entrada, el modelo aplica cambios concretos ("Make the height 120 instead of 100"), lo que permite flujos de ajuste de dimensiones en herramientas de diseño asistido.
- Construcción de escenas multiobjeto: combinando varias generaciones individuales (fox, lighthouse, boat, barrel) con un script de escena que coloca y recolorea los objetos, como en el ejemplo Foxglove Bay del autor.
- Educación y demostraciones de generación procedural: el modelo cabe en CPU y en GPUs de consumo, lo que facilita talleres y demos en navegador mediante el Space del autor.
- Generación de assets para impresión 3D o visualización científica: objetos compuestos por primitivas geométricas con dimensiones explícitas en milímetros, exportables a GLB para su posterior procesado.
- Integración en pipelines de contenido sintético: el formato JSON estricto y el prompt determinista facilitan la generación por lotes de programas geométricos para aumentar datasets de entrenamiento de otros modelos 3D.
- Pruebas de concepto de agentes de diseño: el par plan + programa permite que un sistema externo valide el plan antes de ejecutar la geometría, reduciendo errores en la fase de render.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en safetensors (fp16/bf16): aproximadamente 1 GB de pesos más overhead de activaciones; el checkpoint original ocupa 988 MB.
- VRAM estimada en GGUF cuantizado (Q4/Q5): por debajo de 500 MB de pesos, apto para CPU y GPUs integradas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este tamaño. Funciona en Apple Silicon vía MPS y en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers (versión 5.18.0 según el ejemplo del autor), llama.cpp u Ollama mediante los ficheros GGUF del repo, y text-generation-inference (etiqueta del repo). El autor proporciona un script `generate.py` para línea de comandos.
- Latencia y throughput estimados: no disponibles de forma explícita; el ejemplo limita la generación a 1450 tokens nuevos, lo que en GPU de consumo se resuelve en pocos segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| crawlshark/sculpture | 494 M | no disponible (ejemplo limita a 2040 tokens totales) | Texto a programa geométrico procedural | Apache 2.0 | Hugging Face, GGUF, Space en navegador |
| Qwen/Qwen2.5-Coder-0.5B | 494 M | 32.768 tokens (modelo base) | Generación de código general | Apache 2.0 | Hugging Face |
| Modelos text-to-3D basados en difusión (p. ej. Shap-E, TripoSR) | cientos de millones a miles de millones | no aplica | Texto/imagen a malla 3D directa | variable | Hugging Face, repositorios propios |

La comparación con modelos de difusión text-to-3D es cualitativa: Sculpture no genera mallas directamente, sino programas procedurales, lo que reduce el coste computacional y permite edición paramétrica, a cambio de limitarse a objetos formados por primitivas geométricas. Frente a su modelo base Qwen2.5-Coder-0.5B, Sculpture sacrifica generalidad de código para especializarse en el formato plan + programa JSON.

## Limitaciones y advertencias

- El modelo solo entiende inglés y no admite otros idiomas.
- Está especializado en objetos individuales compuestos por partes geométricas; para escenas multiobjeto el autor recomienda usar la pestaña Build de Studio, no el modelo directamente.
- Las medidas exactas pueden desviarse entre ejecuciones; el autor advierte de que las dimensiones pueden variar según el runtime.
- El formato de prompt es estricto: debe comenzar por `Request:`, incluir opcionalmente `Input:` con JSON compacto y terminar en `Plan:` sin salto de línea final.
- El ejemplo de inferencia rechaza entradas de más de 1650 tokens y limita la salida a 1450 tokens nuevos.
- Riesgo de alucinación en programas geométricos: el decodificador puede rechazar programas con tipos no esperados (solo A, S y B) o el modelo puede no generar el marcador `Program:`.
- El modelo se entrenó sobre datos sintéticos, por lo que su cobertura de objetos reales complejos es limitada.
- La licencia Apache 2.0 permite uso comercial, pero el autor lo describe como checkpoint experimental.
- El runtime de conversión a GLB requiere Node.js 20+, Git y el runtime del dataset, lo que añade dependencias fuera del propio modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crawlshark/sculpture
- Space de generación en navegador: https://huggingface.co/spaces/crawlshark/sculpture
- Space Studio (edición de diseños): https://huggingface.co/spaces/crawlshark/sculpture-studio
- Dataset text-to-3d: https://huggingface.co/datasets/crawlshark/text-to-3d
- GLB de ejemplo Foxglove Bay: https://huggingface.co/crawlshark/sculpture/resolve/main/foxglove-bay.glb
- Prompts y programas generados: https://huggingface.co/crawlshark/sculpture/blob/main/prompts.json
- Script de línea de comandos: https://huggingface.co/crawlshark/sculpture/blob/main/generate.py
- Decodificador en navegador: https://huggingface.co/spaces/crawlshark/sculpture/blob/main/src/decode.js
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
