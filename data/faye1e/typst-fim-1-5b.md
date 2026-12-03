# faye1e/typst-fim-1.5b

## Resumen

typst-fim-1.5b es un ajuste fino mediante LoRA del modelo Qwen/Qwen2.5-Coder-1.5B, especializado en completado de codigo de tipo fill-in-the-middle (FIM) para Typst, el sistema de composicion tipografica moderno alternativo a LaTeX. Lo desarrolla el autor independiente faye1e y esta publicado bajo licencia Apache-2.0. El modelo resuelve un problema muy concreto: ofrecer autocompletado contextual en editores para el lenguaje Typst, un ecosistema con escaso soporte en asistentes de codigo generalistas.

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5-Coder-1.5B, con 1.543.714.304 parametros totales (aproximadamente 1,5 mil millones), y hereda su tokenizador y sus tokens especiales de FIM (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`). El ajuste se realizo sobre 50.906 ejemplos de FIM verificados por compilacion y 5.567 documentos Typst planos, con validacion estricta de que cada fichero compila con `typst 0.15.1`.

Su relevancia actual radica en que demuestra un flujo de trabajo reproducible de especializacion de un modelo pequeno de codigo sobre un lenguaje de nicho, con evaluacion basada en compilacion real en lugar de solo similitud textual, y con artefactos listos para despliegue local en GPU de consumo (GGUF Q8_0 y Q4_K_M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino LoRA |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens en entrenamiento; 8.192 configurados en el ejemplo de llama.cpp |
| Tipos de cuantizacion | GGUF Q8_0, GGUF Q4_K_M, safetensors fp16, adaptador PEFT LoRA |
| Idiomas soportados | en (segun model card); el lenguaje objetivo es Typst |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp16), GGUF (Q8_0, Q4_K_M), adaptador PEFT LoRA |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, tomado de Qwen2.5-Coder-1.5B y especializado mediante LoRA en fp16 con pesos de adaptador en fp32. El ajuste se aplica sobre las siete proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) con rango 32, alpha 64 y dropout 0.05, lo que supone 36.929.536 parametros entrenables (2,34% del total). El enmascaramiento de perdida se aplica solo a los tokens de completado, no al prompt, y las secuencias que superan 2.048 tokens se recortan por la izquierda conservando el token `<|fim_prefix|>` inicial.

Los datos de entrenamiento se recopilaron de la ultima version de cada paquete en `typst/packages` (commit `c46da27452ad970fbf0c94c2e03dc7ddad16692b`) y del subconjunto Typst de `TechxGenus/Typst-Train`, filtrando solo ficheros con licencias permisivas (MIT, Apache-2.0, MIT-0, Unlicense, BSD, ISC, CC0-1.0). Tras deduplicacion exacta y near-deduplicacion MinHash (shingles de 5 tokens, umbral Jaccard 0,8), quedaron 12.888 ficheros de 1.999 claves de repositorio, divididos en 90% entrenamiento, 5% validacion y 5% evaluacion sin solapamiento entre splits. El entrenamiento fue de 1 epoca (1.765 pasos), decaimiento coseno, learning rate pico 2e-4, 3% de warmup y batch efectivo de 32. La perdida de validacion bajo de 0,9497 en el paso 200 a 0,8618 en el paso 1.765.

## Capacidades

- Completado de codigo fill-in-the-middle para Typst usando el formato `<|fim_prefix|>...<|fim_suffix|>...<|fim_middle|>`.
- Generacion de documentos Typst completos (5.567 documentos planos en el entrenamiento).
- Comprension de construcciones tipicas de Typst: `#set`, `#show`, funciones, marcado (`=`, `*`, `_`), matematicas (`$ ... $`), imports y paquetes.
- Generacion determinista con decodificacion greedy para completados de una sola linea.
- Parada controlada mediante tokens especiales `<|endoftext|>`, `<|file_sep|>` y `<|fim_pad|>`, ademas de salto de linea en completados de linea unica.
- Soporte de tool calling / function calling: no disponible explicitamente en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a completado, no a razonamiento agentico.
- Capacidades multilingues: limitadas al ingles como idioma declarado y a Typst como lenguaje objetivo.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Autocompletado en editores de Typst: el modelo recibe el prefijo y el sufijo del documento y genera el fragmento intermedio, integrándose en plugins de VS Code, Neovim o Helix mediante una peticion HTTP a `/completion` con `temperature: 0.0`.
- Generacion de tablas y figuras tipograficas: dado un `#set page(...)` y un encabezado, el modelo completa la estructura de tablas, figuras o ecuaciones, aprovechando que fue entrenado sobre documentos que compilan con `typst 0.15.1`.
- Asistente de migracion desde LaTeX: el modelo puede completar fragmentos de codigo Typst equivalente a construcciones LaTeX, reduciendo el trabajo manual en la conversion de documentos academicos.
- Generacion de plantillas de articulos y documentos: partiendo de un esqueleto minimo, el modelo rellena secciones, metadatos y estilos, util para autores que no dominan la sintaxis de Typst.
- Servicio local de bajo coste: el GGUF Q4_K_M (940,4 MiB) permite desplegar el modelo en una GPU de 6 GB o incluso en CPU, con velocidad de decodificacion de 97,4 tok/s, adecuado para equipos de desarrollo modestos.
- Pipeline de documentacion tecnica: integrado en un flujo de CI que valide la compilacion con `typst compile`, el modelo puede proponer completados que luego se verifican automaticamente antes de fusionarse.
- Formacion y prototipado de modelos de codigo especializados: el repositorio incluye el adaptador LoRA y los scripts de entrenamiento, lo que permite reutilizar el flujo para otros lenguajes de nicho.

## Benchmarks y rendimiento

La model card describe una evaluacion sobre 427 casos FIM estrictamente no vistos, en 73 grupos de repositorio y 244 ficheros, con decodificacion greedy y limite de 64 tokens, puntuados en el mismo entorno `typst 0.15.1` donde las 427 respuestas de referencia compilan a 1,0000. Sin embargo, el texto proporcionado se corta en la seccion "Overall metrics", por lo que no se dispone de las cifras concretas de compilacion ni de comparacion con el modelo base.

| Metrica | Resultado |
|---|---|
| Casos de evaluacion FIM | 427 (73 grupos de repositorio, 244 ficheros) |
| Tasa de compilacion de referencia | 1,0000 |
| Perdida de validacion final | 0,8618 (paso 1.765) |
| Perdida de validacion inicial | 0,9497 (paso 200) |
| Resultados de compilacion del modelo | no disponible en la informacion proporcionada |
| Comparacion con el modelo base | no disponible en la informacion proporcionada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,0 GiB para safetensors fp16; 1.570,3 MiB para GGUF Q8_0; 940,4 MiB para GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU con 6 GB o mas para Q8_0 (recomendacion del autor); GPUs de 4 GB para Q4_K_M; A100, H100 o RTX 4090 para servir fp16 con vLLM o transformers.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares con 6 GB o mas; Q4_K_M cabe en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (formato GGUF), vLLM (safetensors fp16), transformers con `AutoModelForCausalLM`, TGI (tag `text-generation-inference`), y PEFT para cargar el adaptador sobre el modelo base.
- Latencia y throughput: TTFT inferior a 300 ms con Q8_0 en GPU de 6 GB o mas (segun el autor); 97,4 tok/s de decodificacion con Q4_K_M.
- Contexto en despliegue: el ejemplo de llama.cpp usa `-c 8192`, aunque el entrenamiento se realizo con secuencias de 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| typst-fim-1.5b | 1,54 B | 2.048 (entrenamiento) | FIM en Typst | Apache-2.0 | Hugging Face, GGUF, LoRA |
| Qwen2.5-Coder-1.5B (base) | 1,54 B | 32.768 (nativo Qwen2.5) | Codigo general | Apache-2.0 | Hugging Face, amplia cuantizacion |
| Qwen2.5-Coder-7B | 7,6 B | 32.768 (nativo Qwen2.5) | Codigo general | Apache-2.0 | Hugging Face, amplia cuantizacion |
| Modelos FIM especificos para LaTeX | no disponible | no disponible | LaTeX | no disponible | no disponible |

La comparacion cuantitativa de rendimiento frente a estos modelos no esta disponible en la informacion proporcionada. La ventaja principal de typst-fim-1.5b frente al modelo base es la especializacion en Typst y el formato FIM, mientras que su desventaja es el contexto efectivo de 2.048 tokens y la ausencia de capacidades generales de codigo fuera de Typst.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en Typst; su rendimiento en otros lenguajes de programacion puede degradarse respecto al modelo base.
- La longitud de contexto efectiva es de 2.048 tokens durante el entrenamiento; secuencias mas largas se recortaron por la izquierda, lo que puede afectar a documentos extensos.
- El idioma declarado es unicamente ingles; no se garantiza soporte de otros idiomas en los comentarios o textos generados.
- Riesgo de alucinacion en APIs de paquetes Typst: puede generar llamadas a funciones o paquetes inexistentes, por lo que se recomienda validar con `typst compile` antes de usar el resultado.
- La evaluacion se limita a 427 casos FIM; no hay datos publicados de benchmarks estandar ni de comparacion con el modelo base en la informacion disponible.
- El modelo se entreno solo con ficheros de licencias permisivas, lo que puede introducir sesgo hacia ciertos estilos de codigo y limitar la diversidad de patrones.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-1.5B debe cumplir tambien su propia licencia Apache-2.0.
- El repositorio tiene 696 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- El modelo apunta a Typst 0.15.1; versiones posteriores del compilador pueden introducir cambios de sintaxis no cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faye1e/typst-fim-1.5b
- Repositorio fuente: https://github.com/monicafaye/typst-fim
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset typst/packages: https://huggingface.co/datasets/typst/packages
- Dataset TechxGenus/Typst-Train: https://huggingface.co/datasets/TechxGenus/Typst-Train
- Sitio oficial de Typst: https://typst.app/
