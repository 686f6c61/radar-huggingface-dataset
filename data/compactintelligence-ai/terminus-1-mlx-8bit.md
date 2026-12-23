# compactintelligence-ai/Terminus-1-MLX-8bit

## Resumen

Terminus 1 MLX 8-bit es la build cuantizada a 8 bits en formato MLX de Terminus 1, un modelo de lenguaje compacto de 1,57B parámetros desarrollado por compactintelligence-ai y optimizado para ejecución en Apple Silicon (CPU/GPU unificada vía MLX). El modelo está diseñado como un "small language model" multilingüe con foco explícito en lenguas índicas: inglés, hindi, bengalí, tamil, telugu, marathi, guyaratí, canarés y malabar.

La arquitectura, denominada `spark2_5` en el código del repositorio, combina atención deslizante (sliding window de 512 tokens) con atención completa en un patrón de 7 bloques de [3 capas de ventana deslizante + 1 de atención completa], sumando 28 capas en total con un hidden size de 2048. Esta hibridación reduce el coste de atención en contextos largos manteniendo acceso global periódico.

Su relevancia actual radica en cubrir el nicho de inferencia local en dispositivos Apple con soporte multilingüe índico, algo poco común en modelos de este tamaño, bajo una licencia que permite uso comercial gratuito por debajo de 1 millón de USD de facturación anual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (`spark2_5`): 28 capas, patrón 7 × [3 sliding-window + 1 full attention], hidden size 2048, 8 query heads, 2 KV heads, head dim 256, sigmoid output gate |
| Parametros totales | 1,57B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; ventana deslizante de 512 tokens por capa, con atención completa intercalada |
| Tipos de cuantizacion | 8-bit (esta build); el modelo base dispone también de 4-bit, BF16 y GGUF |
| Idiomas soportados | Inglés, hindi, bengalí, tamil, telugu, marathi, guyaratí, canarés, malabar (y hinglish según tags) |
| Licencia | Compact Open Model License v1.0 (gratuita para investigación y uso comercial por debajo de 1 M USD de ingresos anuales) |
| Formato de pesos | MLX safetensors (repo de 1,8 GB) |
| Vocabulario | 65.536 tokens |
| Librería | mlx-lm (versión recomendada 0.32.2) con `trust_remote_code` |

## Arquitectura y entrenamiento

Terminus 1 emplea un transformer decoder-only con una innovación estructural clave: atención híbrida por bloques. Cada bloque de 4 capas contiene 3 capas con ventana deslizante de 512 tokens y 1 capa de atención completa, repetido 7 veces hasta las 28 capas totales. Esto reduce el coste computacional y de memoria KV en secuencias largas, manteniendo propagación de información global cada 4 capas. La atención usa GQA (8 query heads, 2 KV heads) con head dim 256 y una puerta sigmoide en la salida de atención.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o instrucción supervisada. El tokenizer tiene un vocabulario de 65.536 entradas, coherente con el soporte multilingüe índico. La model card menciona un modo "thinking" controlable mediante `enable_thinking` en la plantilla de chat, pero no se detalla su entrenamiento.

## Capacidades

- Generación de texto conversacional multilingüe en inglés y ocho lenguas índicas (hindi, bengalí, tamil, telugu, marathi, guyaratí, canarés, malabar).
- Razonamiento básico y aritmética (la model card indica que la build 4-bit fue verificada en identidad, hindi y aritmética en un Apple M2).
- Modo de razonamiento controlable mediante la plantilla de chat (`enable_thinking`), con etiquetas think.
- Soporte de chat multi-turno mediante `apply_chat_template`.
- Ejecución on-device en CPU/GPU de Apple Silicon vía MLX.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse íntegramente en un Apple M2 o superior sin conexión a red, gestionando conversaciones multi-turno en hindi, tamil o inglés gracias a su tokenizer de 65.536 entradas y plantilla de chat integrada.
- Atención al cliente en lenguas índicas: adecuado para desplegar chatbots en hindi, bengalí o tamil en entornos con presupuesto de cómputo reducido, aprovechando la licencia comercial gratuita por debajo de 1 M USD de ingresos.
- Aplicaciones educativas offline: generación de explicaciones sencillas (por ejemplo, "explica la fotosíntesis en bengalí") en dispositivos sin conectividad, un caso realista para zonas con infraestructura limitada.
- Prototipado rápido de pipelines de generación de texto: la build MLX 8-bit permite iterar en local con `mlx_lm.generate` antes de escalar a BF16 o a un servidor con GGUF/Ollama.
- Traducción y paráfrasis entre inglés y lenguas índicas: el soporte multilingüe y el vocabulario amplio lo hacen útil para tareas de reescritura y adaptación de contenido en estos idiomas.
- Generación de texto en aplicaciones de escritorio macOS: integrable mediante la librería `mlx-lm` en apps nativas que requieran inferencia local con baja latencia y sin dependencias de nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo de pesos ocupa 1,8 GB en 8-bit; en Apple Silicon la memoria unificada necesaria para inferencia ronda los 2-3 GB incluyendo overhead de KV cache y runtime.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) para la build MLX. No está pensada para GPUs NVIDIA/AMD en este formato.
- Cabe en GPUs de consumo: sí, en cualquier Mac con al menos 8 GB de memoria unificada; la model card confirma ejecución en un Apple M2.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 recomendada) con `trust_remote_code`; para otros entornos existen builds GGUF (compatible con llama.cpp/Ollama) y BF16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas índicos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Terminus 1 MLX 8-bit | 1,57B | Ventana deslizante 512 + atención completa intercalada | Sí (8 lenguas) | Compact Open Model License v1.0 | MLX, GGUF, BF16, Ollama |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables de referencia con datos verificables para contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La model card advierte explícitamente de que la build 8-bit no ha sido revalidada tras la actualización del loader; solo la 4-bit se verificó en un Apple M2 para identidad, hindi y aritmética.
- La salida cuantizada puede diferir de la versión BF16 en calidad y precisión.
- Requiere `trust_remote_code=True` y revisión del archivo `spark2_5.py` antes de ejecutar código remoto, lo que introduce un riesgo de seguridad si no se audita.
- La ventana deslizante de 512 tokens por capa limita la retención de información local; aunque hay capas de atención completa intercaladas, no se documenta la longitud de contexto efectiva máxima.
- No se documentan sesgos específicos, pero al ser un modelo pequeño (1,57B) entrenado con foco en lenguas índicas, es esperable un riesgo elevado de alucinación en tareas factuales complejas.
- La licencia restringe el uso comercial gratuito a empresas con ingresos anuales inferiores a 1 M USD; por encima de ese umbral se requiere acuerdo comercial.
- No se documenta soporte de tool calling ni capacidades de agente, lo que limita su uso en pipelines automatizados complejos.
- El pipeline `text-generation` y la librería `mlx` implican que el formato no es directamente portable a entornos CUDA sin conversión previa (por ejemplo, a GGUF).

## Enlaces

- Hugging Face: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX-8bit
- Modelo base BF16: https://huggingface.co/compactintelligence-ai/Terminus-1
- Build GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- Ollama: https://ollama.com/compactintelligence/terminus-1
- GitHub: https://github.com/varun29-git/terminus-1
- Integración MLX: https://github.com/varun29-git/terminus-1/tree/main/integrations/mlx
- Demo Space: https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
- Colab quickstart: https://colab.research.google.com/github/varun29-git/terminus-1/blob/main/notebooks/terminus1_quickstart.ipynb
- Blog de investigación: https://compactintelligence.in/blog/terminus-1
