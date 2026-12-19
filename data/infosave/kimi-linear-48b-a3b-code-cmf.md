# infosave/Kimi-Linear-48B-A3B-Code-CMF

## Resumen

Kimi-Linear-48B-A3B-Code-CMF es un reempaquetado cuantizado y especializado en codigo del modelo moonshotai/Kimi-Linear-48B-A3B-Instruct, publicado por el usuario infosave en el formato CMF (Cortiq Model Format). Se trata de un modelo Mixture-of-Experts (MoE) de 48.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, disenado originalmente por Moonshot AI con arquitectura Kimi Delta Attention (KDA) y atencion completa NoPE MLA. Este build concreto reduce el checkpoint original de 98 GB en bf16 a un unico archivo de 17,7 GB mediante cuantizacion q4t y una poda selectiva de expertos guiada por frecuencias de enrutamiento medidas sobre un corpus de codigo.

La relevancia practica del modelo radica en que permite ejecutar un MoE de 48B en hardware de consumo: cabe en una GPU de 24 GB (RTX A5000, RTX 4090) y en un MacBook con 24 GB de RAM unificada, con velocidades de decodificacion de 164 tok/s en CUDA y 11,1 tok/s en Apple Silicon. El precio de esta compacidad es una especializacion fuerte en codigo y texto tecnico: la poda retiene aproximadamente 160 de los 256 expertos por capa, los que cubren el 95% de la masa de enrutamiento en codigo, por lo que el modelo no es adecuado como sustituto generalista del original.

El formato CMF esta disenado para inferencia sin Python, con un runtime en Rust (cortiq-cli) que sirve el archivo mediante mmap y expone una API compatible con OpenAI. La licencia MIT se hereda del modelo base, lo que facilita su uso comercial y su integracion en pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas KDA (Kimi Delta Attention) y capas de atencion completa NoPE MLA |
| Parametros totales | 48B (48.000 millones) |
| Parametros activos | A3B (~3.000 millones por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4t (cuantizacion de 4 bits del formato CMF); checkpoint original en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | CMF (Cortiq Model Format), archivo unico de 17,7 GB servido por mmap |
| Modelo base | moonshotai/Kimi-Linear-48B-A3B-Instruct |
| Tamano del repositorio | 17,7 GB |
| Libreria de inferencia | cortiq (runtime en Rust, sin Python) |

## Arquitectura y entrenamiento

El modelo parte de Kimi-Linear-48B-A3B-Instruct de Moonshot AI, un transformer MoE que alterna capas de Kimi Delta Attention (KDA) con capas de atencion completa NoPE MLA. KDA aplica una regla delta con decaimiento por canal, convoluciones cortas por proyeccion y una normalizacion de salida con compuerta sigmoide; el router MoE usa una compuerta sigmoide con sesgo de seleccion (noaux selection bias), lo que permite enrutar sin perdida auxiliar. El runtime cortiq ejecuta estas tres piezas nativamente, incluida la tabla de rangos de tiktoken, que se convierte a tokenizer.json estandar en el momento de la conversion.

El proceso de creacion de este build tiene tres fases documentadas por el autor. Primero, una conversion en Rust por streaming del checkpoint bf16 de 98 GB a q4t, produciendo un archivo CMF de 27,7 GB. Segundo, una calibracion sobre un corpus representativo de codigo con `CMF_MOE_STATS`, que registra las frecuencias de enrutamiento por capa y experto; el hallazgo clave es que en codigo los 64 expertos mas usados de 256 concentran el 73% de la masa de enrutamiento. Tercero, un proceso de defragmentacion (`cortiq moe-defrag`) que, por cada capa, conserva el conjunto minimo de expertos que cubre el 95% de esa masa (aproximadamente 160 de 256), renumera los expertos en un prefijo denso y recorta tanto las filas del router como el sesgo de seleccion noaux para que coincidan. La semantica en tiempo de ejecucion es equivalente a aplicar una mascara de expertos, de modo que la perplejidad del archivo recortado es identica bit a bit a la de enmascarar el archivo completo. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion, con especial rendimiento en texto tecnico.
- Razonamiento paso a paso y resolucion de problemas de programacion (el modelo base es una variante Instruct).
- Soporte de tool calling y function calling, heredado del modelo base Instruct.
- Capacidad de agentes y razonamiento multi-paso, sujeta a la ventana de contexto del modelo base (no disponible en la informacion proporcionada).
- Capacidades multilingues: no disponible; el modelo card no documenta idiomas soportados.
- Modo de pensamiento (thinking mode): no disponible.
- Vision y audio: no disponibles; el pipeline es text-generation.
- Servido mediante API compatible con OpenAI a traves de `cortiq serve`.
- Ejecucion local sin Python, con runtime en Rust y carga por mmap.

## Casos de uso

- Asistente de programacion local en estacion de trabajo: con 17,7 GB en disco y 24 GB de VRAM o RAM unificada, el modelo puede servir autocompletado y generacion de funciones en un IDE mediante `cortiq serve`, sin depender de la nube y con 164 tok/s de decodificacion en CUDA.
- Generacion de codigo en pipelines de CI/CD: la API compatible con OpenAI permite integrar el modelo en scripts de revision de codigo o generacion de tests; su naturaleza local evita enviar codigo propietario a terceros.
- Refactorizacion y explicacion de codigo heredado: el modelo esta calibrado sobre codigo, por lo que tareas de resumen de funciones, generacion de documentacion tecnica y traduccion entre lenguajes son su dominio natural.
- Prototipado en portatiles Apple Silicon: con 11,1 tok/s en un MacBook de 24 GB, es viable para sesiones interactivas de programacion asistida sin GPU dedicada.
- Servidor de inferencia en GPU de gama media: una RTX A5000 o RTX 4090 de 24 GB puede atender peticiones concurrentes con 2.210 tok/s de prefill para prompts de 4.096 tokens y 134 tok/s de decodificacion posterior.
- Evaluacion de arquitecturas MoE y tecnicas de poda: el build documenta el metodo de defragmentacion por masa de enrutamiento, lo que lo convierte en una referencia practica para investigadores que estudian compresion de MoE.
- Generacion de texto tecnico y documentacion de API: dentro de su especializacion, el modelo mantiene una perplejidad en codigo de 7,30 frente a 7,11 del q4t completo (+2,7%), un coste bajo para la reduccion de tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas de perplejidad y velocidad:

| Metrica | bf16 original | CMF q4t completo | Este archivo (Code-CMF) |
|---|---|---|---|
| Tamano | 98 GB | 27,7 GB | 17,7 GB |
| Perplejidad en codigo (held-out) | no disponible | 7,11 | 7,30 (+2,7%) |
| Decodificacion, M4 MacBook 24 GB | no disponible | 4,8 tok/s (con paginacion) | 11,1 tok/s |
| Decodificacion, RTX A5000 24 GB (CUDA) | no disponible | no disponible | 162,6-164,1 tok/s |
| Decodificacion, RTX A5000 24 GB (Vulkan) | no disponible | no disponible | 96,6-97,6 tok/s |

Rendimiento detallado en RTX A5000 24 GB con cortiq 0.8.98:

| Modo | CUDA | Vulkan |
|---|---|---|
| Decodificacion | 162,6-164,1 tok/s | 96,6-97,6 tok/s |
| Prompt de 4.096 tokens | 2.210-2.255 tok/s (primer token 1,82-1,85 s) | 507 tok/s |
| Decodificacion tras prompt de 4.096 tokens | 134,4-136,1 tok/s | 67,7-72,0 tok/s |

## Requisitos de hardware

- VRAM/RAM estimada: 17,7 GB de pesos en disco; el archivo cabe completo en 24 GB de memoria, lo que evita la paginacion que penaliza al q4t completo (27,7 GB).
- GPU recomendadas: RTX A5000 24 GB (medida por el autor), RTX 4090 24 GB (mismo tamano de VRAM, no medida), H100 y A100 con holgura sobrada.
- Cabe en GPU de consumo: si, en cualquier GPU con 24 GB o mas de VRAM; en Apple Silicon, en equipos con 24 GB de memoria unificada (MacBook M4 medido a 11,1 tok/s).
- Opciones de despliegue: cortiq-cli (runtime en Rust, `cargo install cortiq-cli`, con feature `cuda` para backend NVIDIA), backend Vulkan/DX12 por defecto, `cortiq serve` para API compatible con OpenAI. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, ya que el formato CMF es propio.
- Latencia y throughput: primer token en 1,82-1,85 s para un prompt de 4.096 tokens en CUDA; 162,6-164,1 tok/s de decodificacion en CUDA y 96,6-97,6 tok/s en Vulkan sobre RTX A5000.
- Almacenamiento: 17,7 GB para el archivo; el autor indica que se necesitan 30,7 GB libres para reconvertir el modelo completo desde el checkpoint original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-Linear-48B-A3B-Code-CMF (este) | 48B totales, ~3B activos | no disponible | ppl codigo 7,30; 164 tok/s en RTX A5000 | MIT | Hugging Face, formato CMF |
| moonshotai/Kimi-Linear-48B-A3B-Instruct (base) | 48B totales, ~3B activos | no disponible | referencia del build; bf16 de 98 GB | MIT | Hugging Face, safetensors |
| CMF q4t completo (27,7 GB) | 48B totales, ~3B activos | no disponible | ppl codigo 7,11; 4,8 tok/s en M4 24 GB | MIT | Hugging Face |
| Bonsai-1.7B CMF | 1,7B | no disponible | no disponible | no disponible | Hugging Face, para movil |

La comparativa con modelos de otros fabricantes del mismo tamano no esta disponible en la informacion proporcionada. Frente al modelo base, este build sacrifica 2,7% de perplejidad en codigo a cambio de reducir el tamano de 98 GB a 17,7 GB y multiplicar por 2,3 la velocidad en equipos de 24 GB. Frente al q4t completo, gana velocidad estructural (cabe en cache de paginas) y pierde cobertura de expertos fuera de codigo.

## Limitaciones y advertencias

- Especializacion fuerte: la poda de expertos se realizo con estadisticas de enrutamiento sobre codigo; el modelo rinde peor en uso generalista y el autor recomienda reconvertir el modelo completo para esos casos.
- Perdida de calidad medible: la perplejidad en codigo sube de 7,11 a 7,30 (+2,7%) respecto al q4t completo; no hay datos de degradacion en otras tareas.
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo de codigo, puede generar APIs o funciones inexistentes.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no se documentan en la ficha; deben consultarse en el modelo base.
- Restricciones de licencia: MIT, heredada del modelo base; los pesos son de Moonshot AI y el reempaquetado solo cambia el formato de almacenamiento y el conjunto de expertos servido. Uso comercial permitido.
- Dependencia de un runtime propio: el formato CMF solo se sirve con cortiq-cli; no hay soporte documentado en vLLM, llama.cpp u Ollama, lo que limita la portabilidad a otros ecosistemas.
- Requisito de memoria: 17,7 GB no caben en GPU de 16 GB ni en telefonos; el autor remite a builds CMF mas pequenos para movil.
- Estado del repositorio: 739 descargas y 2 likes en el momento de la consulta; es un build de terceros, no oficial de Moonshot AI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Kimi-Linear-48B-A3B-Code-CMF
- Modelo base: https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct
- Repositorio del runtime y formato CMF: https://github.com/infosave2007/cmf
- Aplicacion movil CMF: https://github.com/infosave2007/cmfmobile
- Crate cortiq-core en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
- Build CMF para movil (Bonsai-1.7B): https://huggingface.co/infosave/Bonsai-1.7Bcmf
- Build CMF para movil (Nanbeige 4.2 3B): https://huggingface.co/infosave/Nanbeige4.2-3Bcmf
