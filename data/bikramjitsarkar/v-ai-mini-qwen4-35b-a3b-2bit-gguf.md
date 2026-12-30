# bikramjitsarkar/V-AI-Mini-Qwen4-35B-A3B-2bit-GGUF

## Resumen

V-AI-Mini-Qwen4-35B-A3B-2bit-GGUF es una cuantización GGUF de 2 bits de un modelo MoE derivado de Qwen 4 35B-A3B, desarrollada por Vikramjit Sarkar (bikramjitsarkar) y publicada el 27 de diciembre de 2026. El objetivo es ofrecer un modelo de código y agentes con arquitectura de mezcla de expertos en un único fichero de aproximadamente 15 GB, apto para ejecutarse en tarjetas de 16 GB de VRAM mediante llama.cpp o LM Studio. El modelo completo declarado en metadatos del Hub cuenta con 55.518.065.792 parámetros, aunque la model card atribuye la cifra de 56B al conteo de la tabla de vocabulario por parte del verificador de Hugging Face; la etiqueta "A3B" indica 3 mil millones de parámetros activos por token.

La propuesta se apoya en una inspiración BitNet: los expertos trabajan con valores ternarios (−1, 0, +1) más un cuarto nivel (+2), codificados en 2 bits. La model card afirma que el modelo es 54 % más pequeño que la variante 4-bit de V AI y que escribe código en modo agente con soporte de tool calling; también indica que la velocidad de lectura es 6 veces superior y la de generación de código 1,5 veces superior con respecto a V AI 4-bit sobre la misma GPU.

Es relevante ahora porque combina un modelo grande por parámetros totales con una huella de memoria reducida y un formato estándar (GGUF) para inferencia local, con una variante opcional de visión (fichero mmproj) y un borrador de decodificación especulativa (Vikram MTP) para acelerar la generación.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), cuantización de 2 bits derivada de Qwen 4 35B-A3B, inspirada en BitNet (valores ternarios −1, 0, +1 más +2) |
| Parámetros totales | 55.518.065.792 según metadatos del Hub (la model card indica que Hugging Face muestra 56B por incluir la tabla de vocabulario) |
| Parámetros activos | 3B (denominación "A3B") |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 2-bit en los expertos (fichero Q1_0, 15,0 GB); tabla de vocabulario cuantizada a 1 bit; mmproj en F16 (0,9 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio); requiere llama.cpp build b13043 o superior |

## Arquitectura y entrenamiento

El modelo base es bikramjitsarkar/V-AI-35B-A3B, un MoE de clase Qwen 4 con 35B en la denominación del autor y 55,5B de parámetros totales en los metadatos del Hub; unos 3B activos por token. Esta versión es una cuantización de 2 bits: los expertos almacenan cuatro valores por peso (−1, 0, +1 y +2), encajados en 2 bits, mientras que la tabla de vocabulario se reduce a 1 bit. La model card califica el enfoque de "BitNet-inspired" y "ternary-hybrid".

Según la model card, el entrenamiento se realizó en dos pasos: primero se entrenó V AI sobre 474 ejemplos de código, corrección de errores y uso de herramientas, generados y verificados en el ordenador del autor; después se reentrenaron los expertos para operar con 2 bits por peso, usando el V AI completo como profesor y los propios chats de entrenamiento como parte de las lecciones. No se detallan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF, DPO u otras técnicas de alineamiento. El repositorio utiliza cuantización con imatrix (la etiqueta "imatrix" aparece en los tags).

Incluye un fichero opcional mmproj (proyección multimodal) de 0,9 GB que habilita la entrada de imágenes, y un borrador de decodificación especulativa externo, Vikram MTP (1 GB), que el autor recomienda para acelerar la inferencia con los parámetros de llama.cpp indicados en la model card.

## Capacidades

- Generación de texto y razonamiento.
- Generación y edición de código, según la model card orientado a coding y agentes.
- Tool calling y function calling.
- Uso como agente y razonamiento en varios pasos ("agent", "tool-use", "reasoning" en los tags).
- Capacidades multimodales: entrada de imágenes (image-text-to-text) mediante el fichero mmproj opcional.
- Conversación (etiqueta "conversational").
- Idiomas: inglés como único idioma declarado.
- Despliegue compatible con la API OpenAI de llama-server (`http://localhost:8080/v1`).
- Decodificación especulativa mediante el borrador Vikram MTP con `--spec-type draft-mtp`.

## Casos de uso

- Asistente de código en local: ejecutado con llama-server en una GPU de 16 GB, el modelo puede usarse para completar funciones y corregir errores sin que el código salga de la máquina; la model card indica que resolvió 127/160 tareas de código y 16/20 errores en una aplicación real.
- Agentes de desarrollo con tool calling: la compatibilidad con la API OpenAI de llama-server permite conectarlo a clientes como OpenCode, que la model card confirma como funcional.
- Aplicaciones de escritorio con V Studio: el autor distribuye una aplicación gratuita para Mac y Windows que selecciona automáticamente el modelo que cabe en el equipo y lo usa para construir aplicaciones, sitios web y juegos.
- Análisis de capturas y diagramas: con el fichero mmproj añadido vía `--mmproj`, el modelo acepta entradas de imagen y texto, útil para revisar interfaces o documentación visual junto a consultas de código.
- Generación de código de baja latencia en un solo equipo: con el borrador Vikram MTP, la model card reporta 273 tok/s en su prueba de velocidad, 182 tok/s al escribir una función corta y entre 181 y 252 tok/s para aplicaciones completas; sin él, unos 118 tok/s.
- Integración con LM Studio: la model card confirma que funciona con el motor llama.cpp 2.90 o superior (aproximadamente 102 tok/s en LM Studio 0.4.19 con ajustes automáticos).
- Pipelines de CI/CD locales: al poderse lanzar como servidor HTTP compatible con OpenAI, se puede invocar desde scripts para tareas de revisión o generación de código en máquinas sin acceso a la nube.

## Benchmarks y rendimiento

La model card publica comparativas propias entre las variantes de V AI, no comparativas contra modelos externos ni resultados sobre benchmarks estándar (MMLU, HumanEval, GSM8K).

| Métrica | V AI Mini (2-bit) | V AI Lite (2-bit) | V AI 4-bit |
|---|---|---|---|
| Tamaño de descarga | 15,0 GB | 17,9 GB | 32,7 GB |
| Velocidad con Vikram MTP | 273 tok/s | 287 tok/s | 187 tok/s |
| Tareas de código resueltas | 127 / 160 | 128 / 160 | 127 / 160 |
| Errores corregidos en una app real | 16 / 20 | 16 / 20 | 20 / 20 |

Rendimiento declarado en inferencia (V AI Mini): aproximadamente 118 tok/s sin borrador especulativo; 182 tok/s escribiendo una función corta y 181–252 tok/s generando aplicaciones completas con Vikram MTP; aproximadamente 102 tok/s en LM Studio 0.4.19 con ajustes automáticos. Las condiciones exactas de hardware no se detallan, salvo que el autor indica haberlo ejecutado en una tarjeta de 16 GB.

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica ejecución en una tarjeta de 16 GB; el fichero del modelo ocupa 15,0 GB, el mmproj opcional 0,9 GB y el borrador Vikram MTP 1 GB.
- GPU recomendadas: no disponible detalle por modelo; la model card solo menciona ejecución correcta en una GPU de 16 GB y el uso de V Studio en Mac y Windows.
- Cabe en GPU de consumo: sí, el autor afirma que funciona en una tarjeta de 16 GB, por lo que encaja en VRAM de clase RTX 4080/5080 o similares de 16 GB; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (build b13043 o superior) con `llama-server -m V-AI-Mini-35B-A3B-Q1_0.gguf --jinja --port 8080`; LM Studio con motor llama.cpp 2.90 o superior; cliente OpenCode conectado al servidor OpenAI-compatible; V Studio para Mac y Windows. Ollama no es compatible según la model card (versión 0.40.16 no carga esta clase de GGUF de Qwen 4).
- Extras opcionales: visión con `--mmproj mmproj-V-AI-35B-A3B-v2-F16.gguf`; decodificación especulativa con `-md Vikram-MTP.gguf --spec-type draft-mtp --spec-draft-n-max 5`.
- Latencia y throughput estimados: según la model card, alrededor de 118 tok/s sin borrador y hasta 273 tok/s con Vikram MTP en su configuración de prueba; 102 tok/s en LM Studio. No se aportan medidas de TTFT ni de latencia por petición.

## Comparativa con modelos similares

La única comparativa publicada en la información disponible es interna a la familia V AI:

| Modelo | Parámetros | Cuantización | Tamaño | Velocidad (con Vikram MTP) | Código resuelto | Licencia |
|---|---|---|---|---|---|---|
| V AI Mini (este modelo) | 55,5B totales, 3B activos | 2-bit en expertos, 1-bit en vocabulario | 15,0 GB | 273 tok/s | 127/160 | Apache 2.0 |
| V AI Lite | No disponible | 2-bit | 17,9 GB | 287 tok/s | 128/160 | No disponible |
| V AI 4-bit | No disponible | 4-bit | 32,7 GB | 187 tok/s | 127/160 | No disponible |

No hay datos publicados que comparen este modelo con alternativas externas de la misma categoría (por ejemplo, otros MoE cuantizados de Qwen en 2-project bits) en el material proporcionado.

## Limitaciones y advertencias

- Riesgo de alucinación: es un modelo de código y agentes cuantizado a 2 bits; no se documentan evaluaciones de factualidad ni de seguridad.
- Sesgos: no se aporta información sobre sesgos demográficos, de lenguaje o de dominio; el entrenamiento se describe sobre 474 ejemplos propios, lo que puede limitar la cobertura de estilos y dominios.
- Contexto: la longitud de contexto no está indicada en la información disponible; conviene verificarla en los metadatos del GGUF antes de diseñar flujos de ventana larga.
- Idioma: solo inglés está declarado; no hay garantía de calidad en castellano ni en otros idiomas.
- Compatibilidad: Ollama 0.40.16 no carga este GGUF; el uso de llama.cpp requiere al menos la build b13043.
- Cuantización agresiva: los expertos a 2 bits y la tabla de vocabulario a 1 bit implican degradación numérica respecto al modelo base; la model card reconoce las diferencias de calidad (16/20 frente a 20/20 en la corrección de errores frente a la variante 4-bit).
- Esta ficha documenta una cuantización de terceros; conviene revisar los pesos y el procedimiento de entrenamiento descrito por el autor antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, pero no se ha publicado información sobre términos adicionales o responsabilidades del autor.
- El fichero de visión y el borrador MTP son dependencias opcionales; sin ellos se pierden la entrada de imágenes y la aceleración por decodificación especulativa.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/bikramjitsarkar/V-AI-Mini-Qwen4-35B-A3B-2bit-GGUF)
- [Fichero de pesos GGUF directo](https://huggingface.co/bikramjitsarkar/V-AI-Mini-Qwen4-35B-A3B-2bit-GGUF/resolve/main/V-AI-Mini-35B-A3B-Q1_0.gguf?download=true)
- [Fichero mmproj de visión](https://huggingface.co/bikramjitsarkar/V-AI-Mini-Qwen4-35B-A3B-2bit-GGUF/resolve/main/mmproj-V-AI-35B-A3B-v2-F16.gguf?download=true)
- [Vikram MTP (borrador especulativo)](https://huggingface.co/bikramjitsarkar/Qwen4-35B-A3B-Vikram-MTP-16GB-GGUF)
- [Modelo base V AI 35B A3B](https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B)
- [V AI 4-bit GGUF](https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF)
- [V AI Lite](https://huggingface.co/bikramjitsarkar/V-AI-Lite-Qwen4-35B-A3B-2bit-GGUF)
- [V Studio](https://myvstudio.xyz)
- [Canal de YouTube del autor](https://www.youtube.com/@IamVikramjit)
- [Apoyo al autor (Buy Me a Coffee)](https://buymeacoffee.com/vikramjit)
- [Discussions del modelo](https://huggingface.co/bikramjitsarkar/V-AI-Mini-Qwen4-35B-A3B-2bit-GGUF/discussions)
- [Releases de llama.cpp](https://github.com/ggml-org/llama.cpp/releases)
