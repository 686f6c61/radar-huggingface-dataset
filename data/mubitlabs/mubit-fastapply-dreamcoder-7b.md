# MubitLabs/Mubit-FastApply-DreamCoder-7B

## Resumen

Mubit-FastApply-DreamCoder-7B es un modelo de edicion de codigo basado en difusion enmascarada (masked diffusion), publicado por MubitLabs como un ajuste fino del modelo Dream-org/Dream-Coder-v0-Instruct-7B. A diferencia de los transformers autorregresivos convencionales, emplea un paradigma de difusion de lenguaje que permite decodificacion paralela de tokens, lo que se traduce en aceleraciones significativas en la generacion de parches de codigo. El modelo esta especializado en la tarea de "fast apply", es decir, aplicar ediciones o parches sobre fragmentos de codigo existentes de forma precisa.

El modelo ha sido compilado mediante la tecnica propietaria de "weight-space programming" de Mubit, que segun el autor integra habilidades de dominio directamente en los pesos con un olvido matematicamente acotado. El resultado principal es una mejora sustancial en la validez sintactica del codigo generado (del 38,10 % al 77,14 % de AST valido en Python) y en la tasa de exito de aplicacion de parches en entornos sandbox, aunque los valores absolutos siguen siendo modestos.

Con 7.615.616.512 parametros (aproximadamente 7,6 mil millones), pesos en safetensors y licencia Apache-2.0, el modelo esta orientado a ingles y codigo. Su relevancia radica en explorar la difusion enmascarada como alternativa a la generacion autorregresiva para tareas de edicion de codigo, con soporte de decodificacion paralela adaptativa que alcanza hasta 15,70 veces la velocidad de referencia en tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion enmascarada (masked diffusion LM), base Dream-Coder |
| Parametros totales | 7.615.616.512 (aprox. 7,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, con modulos `vendored_dream_coder/` para carga con `trust_remote_code=False`) |

## Arquitectura y entrenamiento

El modelo se basa en Dream-Coder-v0-Instruct-7B, un transformer de difusion enmascarada para generacion de codigo. En lugar de predecir el siguiente token de forma autorregresiva, el modelo parte de una secuencia con tokens enmascarados y los va desenmascarando de forma iterativa; esto permite decodificar varios tokens por paso de avance (parallel decoding) y ajustar el numero de tokens por paso segun un umbral de confianza.

El ajuste realizado por MubitLabs emplea su tecnica de "weight-space programming", que segun la model card compila habilidades de dominio en los pesos con un olvido acotado matematicamente. El entrenamiento y la evaluacion se realizaron exclusivamente sobre datasets de edicion de codigo de licencia permisiva: Kortix/FastApply-dataset-v1.0 (Apache-2.0), nuprl/EditPackFT (MIT), nuprl/CanItEdit (MIT) y gonglinyuan/safim (CC-BY-4.0). No se detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

Una innovacion destacable es el soporte de decodificacion paralela adaptativa por confianza (umbral `conf >= 0.92`), que reduce los pasos de avance de 192 a 12,1 de media y eleva el throughput de 2,54 a 39,87 tokens por segundo. Tambien se incluyen modulos vendorizados que permiten cargar el checkpoint localmente sin `trust_remote_code`.

## Capacidades

- Edicion y aplicacion de parches de codigo ("fast apply") sobre fragmentos existentes.
- Generacion de codigo en modo infill (relleno de huecos), con soporte FIM (fill-in-the-middle) en Python.
- Decodificacion paralela de tokens con modo adaptativo por confianza y modo fijo.
- Generacion de texto conversacional (pipeline `text-generation`).
- Extraccion de caracteristicas (tag `feature-extraction`).
- Soporte limitado a ingles y codigo; no se documentan capacidades multilingues amplias.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso orientado a agentes.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Aplicacion automatica de parches en pipelines de CI/CD: el modelo recibe un fragmento de codigo y una edicion propuesta y devuelve el codigo modificado, util para integrar sugerencias de revisores o agentes en flujos de integracion continua, aunque la tasa de acierto exacto documentada es baja (0,50 % en FastApply test).
- Asistentes de edicion en IDE: gracias a la decodificacion paralela (hasta 39,87 tok/s) puede ofrecer sugerencias de reescritura de bloques de codigo con menor latencia que un modelo autorregresivo equivalente.
- Relleno de codigo (code infill) en editores: el soporte FIM en Python permite completar funciones a partir de contexto previo y posterior, con un 73,33 % de AST valido en la evaluacion safim.
- Generacion de parches para tareas de refactorizacion acotadas: el modelo puede proponer cambios sintacticamente validos (77,14 % AST valido) que luego se validan con tests en sandbox antes de aplicarse.
- Investigacion en modelos de difusion para codigo: sirve como punto de partida para estudiar decodificacion paralela y edicion no autorregresiva en entornos academicos, dada su licencia Apache-2.0.
- Prototipado de herramientas de "apply patch" en agentes de codigo: util para experimentar con la tarea de aplicar diffs estructurados, aunque requiere validacion posterior por la baja tasa de coincidencia exacta.

## Benchmarks y rendimiento

| Benchmark | Metrica | Base (Dream-Coder-7B) | Mubit-FastApply-DreamCoder-7B |
|---|---|---|---|
| nuprl/CanItEdit (n=105) | Execution pass@1 (sandbox) | 3,81 % (4/105) | 8,57 % (9/105) |
| nuprl/CanItEdit (n=105) | Python AST sintacticamente valido | 38,10 % | 77,14 % |
| Kortix/FastApply test (n=200) | Normalized Exact Patch Apply | 0,00 % | 0,50 % |
| Kortix/FastApply test (n=200) | Strict Byte-Exact Apply | 0,00 % | 0,50 % |
| Kortix/FastApply test (n=200) | Mean Changed-Line Diff F1 | 0,2449 | 0,2487 |
| gonglinyuan/safim (n=60 Python FIM) | First-Line Match / AST-Valid | 38,33 % / 71,67 % | 40,00 % / 73,33 % |
| gonglinyuan/safim (n=60 Python FIM) | Exact Match | 0,00 % | 0,00 % |

Rendimiento de decodificacion paralela (medido en NVIDIA L4 24 GB, BF16):

| Modo de decodificacion | Pasos de avance medios | Throughput (tok/s) | Aceleracion vs. 1 tok/paso | FastApply Exact % |
|---|---|---|---|---|
| Referencia un token por paso | 192,0 | 2,54 | 1,00x | 0,0 % |
| Paralelo fijo (4 tok/paso) | 48,0 | 10,54 | 4,15x | 20,0 % |
| Paralelo adaptativo por confianza (conf >= 0,92) | 12,1 | 39,87 | 15,70x | 20,0 % |

## Requisitos de hardware

- VRAM estimada: en BF16, los 7,6 B de parametros requieren aproximadamente 15,2 GB solo para pesos, mas memoria para activaciones y cache; en la evaluacion se uso una NVIDIA L4 de 24 GB.
- GPU recomendadas: NVIDIA L4 24 GB (configuracion usada por el autor), A100, H100 para mayor throughput; en consumer, RTX 4090 (24 GB) es la opcion mas realista en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas en BF16; con cuantizacion de 8 bits o 4 bits podria caber en GPUs de 16 GB o menos, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: carga via transformers con los modulos `vendored_dream_coder/` y `trust_remote_code=False`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que la arquitectura de difusion enmascarada no es compatible directamente con esos motores autorregresivos.
- Latencia y throughput: 39,87 tok/s con decodificacion adaptativa en L4, frente a 2,54 tok/s en modo de un token por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-FastApply-DreamCoder-7B | 7,6 B | No disponible | Difusion enmascarada, edicion de codigo | Apache-2.0 | Hugging Face |
| Dream-org/Dream-Coder-v0-Instruct-7B | ~7 B | No disponible | Difusion enmascarada, codigo | Apache-2.0 | Hugging Face |
| Modelos autorregresivos de codigo de ~7 B (p. ej. familia Qwen-Coder) | ~7 B | No disponible en esta ficha | Autorregresivo, generacion e infill | Variable | Hugging Face |

La comparacion con modelos autorregresivos de codigo del mismo tamano no puede establecerse con datos de esta ficha, ya que no se aportan resultados de benchmarks cruzados. La referencia directa es el modelo base, sobre el que se observan mejoras en AST valido y pass@1 en sandbox.

## Limitaciones y advertencias

- Las tasas absolutas de exito en aplicacion exacta de parches son muy bajas (0,50 % en FastApply test; 8,57 % pass@1 en CanItEdit), por lo que no es apto para aplicacion automatica sin validacion.
- Riesgo elevado de parches sintacticamente validos pero semanticamente incorrectos: el 77,14 % de AST valido no implica correccion funcional.
- El modelo solo declara soporte de ingles y codigo; no se garantiza rendimiento en otros idiomas naturales.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso en ficheros grandes.
- La arquitectura de difusion enmascarada limita la compatibilidad con motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que complica el despliegue en produccion.
- No se documentan sesgos especificos ni evaluaciones de seguridad; al entrenarse sobre datasets de codigo, puede reproducir patrones o estilos presentes en esos datos.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el modelo deriva de Dream-Coder-v0-Instruct-7B (tambien Apache-2.0); conviene verificar las condiciones de los datasets de entrenamiento citados.
- El checkpoint se publico con fecha de diciembre de 2026 y sin descargas ni likes en el momento de la consulta, por lo que carece de validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-FastApply-DreamCoder-7B
- Modelo base: https://huggingface.co/Dream-org/Dream-Coder-v0-Instruct-7B
- Plataforma Mubit: https://beta.mubit.ai
- Dataset Kortix/FastApply-dataset-v1.0: https://huggingface.co/datasets/Kortix/FastApply-dataset-v1.0
- Dataset nuprl/EditPackFT: https://huggingface.co/datasets/nuprl/EditPackFT
- Dataset nuprl/CanItEdit: https://huggingface.co/datasets/nuprl/CanItEdit
- Dataset gonglinyuan/safim: https://huggingface.co/datasets/gonglinyuan/safim
- Metricas estructuradas: `benchmark_summary.json` en el repositorio del modelo
