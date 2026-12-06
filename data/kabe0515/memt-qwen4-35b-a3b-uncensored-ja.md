# kabe0515/memt-Qwen4-35b-a3b-uncensored-ja

## Resumen

memt-Qwen4-35b-a3b-uncensored-ja es un modelo derivado de Qwen4-35B-A3B (arquitectura MoE de 35B parámetros totales con aproximadamente 3B activos) al que se le ha injertado un mecanismo de memoria persistente denominado MemT, derivado del diseño Native Memory Block de la serie MemT-1.0 de MemTensor. Lo desarrolla el usuario kabe0515 y se apoya en el fine-tune no censurado con corrección de japonés soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed. El objetivo es que el modelo recuerde hechos del usuario entre sesiones sin reentrenar los pesos: los recuerdos se guardan en un fichero de estado externo de unos 5 MiB que el runtime persiste y recarga.

La innovación clave es que el modelo base permanece congelado y los bloques MemT se adjuntan únicamente a las 10 capas de atención completa. La memoria no vive en los pesos, sino en un estado dinámico separado que se puede versionar, sustituir o borrar. Esto permite tener un modelo con capacidades normales de generación más una capa de memoria de largo plazo controlable por el operador.

Es relevante ahora porque propone un patrón práctico para agentes con memoria persistente en local, sin depender de bases de datos vectoriales ni de reentrenamiento. La contrapartida es una dependencia fuerte de un build específico de llama.cpp con soporte MemT, y una licencia "other" que restringe el uso comercial en esta edición no censurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloques MemT (Native Memory Block) en las 10 capas de atención completa; base congelada |
| Parametros totales | 35B (MoE, según nombre del modelo); el campo safetensors del repo indica 5.268.860, dato no coherente con el nombre y probablemente referido solo a un componente |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | Configurado en el ejemplo de servidor con -c 6144; máximo nativo no disponible |
| Tipos de cuantizacion | MXFP4 para el GGUF base (33,03 GB); sidecar MemT en GGUF (~20 MiB); mmproj en F16 |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | other (esta edición es solo para uso no comercial; la edición sobre base oficial es Apache-2.0) |
| Formato de pesos | GGUF (llama.cpp con soporte MemT); safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo parte de un transformer MoE con 35B parámetros totales y aproximadamente 3B activos, del que se congela la totalidad de los pesos. Sobre las 10 capas de atención completa se insertan bloques MemT derivados del diseño Native Memory Block de MemTensor. Estos bloques escriben hechos del usuario en un estado dinámico separado (fichero de estado de unos 5 MiB) que el runtime guarda y recarga; la memoria no se almacena en los pesos del modelo.

El entrenamiento del mecanismo se realizó en dos etapas más un fine-tuning posterior. La etapa A (1.000 pasos) se evaluó en PyTorch con cuantización NF4 y superó la puerta de validación con un 63,0% en dev-200. La etapa B de formato largo cubrió 219 preguntas sobre 20 episodios y alcanzó un 69,86% global. El fine-tuning tipo lista (checkpoint step-1250) es el sidecar recomendado y el que mejores cifras de recuerdo obtiene. El entrenamiento se ejecutó en una Modal A100-80GB y la evaluación en llama.cpp sobre una Tesla V100 de 32 GB. El modelo base es un fine-tune no censurado con corrección de japonés, por lo que hereda ese estilo de respuesta.

## Capacidades

- Generación de texto y razonamiento propios del modelo base Qwen4-35B-A3B, que se mantienen intactos al estar congelado.
- Memoria persistente de largo plazo: recuerda hechos escritos por el usuario entre sesiones mediante el fichero de estado.
- Recuperación sin contexto: el estado por sí solo permite recuperar hechos (evaluado con el conjunto spot-20).
- Entrada de imágenes mediante el proyector de visión mmproj-F16, que se pasa con --mmproj.
- Soporte multilingüe limitado a japonés e inglés.
- Modo agente mediante el harness externo MemT-Harness, con commits de memoria automáticos por turno, ranuras de memoria nombradas y recuerdo condicionado por tema.
- Estilo de respuesta no censurado (edición uncensored), orientado a usos sin filtros de contenido.

## Casos de uso

- Asistente personal con memoria de usuario: el modelo guarda preferencias, datos y hechos que el usuario le cuenta y los recupera en sesiones posteriores cargando el fichero de estado, sin reentrenar ni usar una base vectorial.
- Agente local de escritorio con MemT-Harness: se ejecuta como WebUI local con commits de memoria por turno y ranuras nombradas, útil para flujos de trabajo repetitivos donde el contexto del proyecto debe persistir.
- Atención al cliente en japonés con historial persistente: el estado MemT conserva datos del cliente entre conversaciones, y el contexto configurable de 6.144 tokens cubre turnos multi-interlocutor.
- Asistencia a investigación documental: se cargan hechos y conclusiones en la memoria y se consultan después sin arrastrar todo el contexto en cada prompt.
- Prototipado de agentes con memoria de largo plazo: sirve como banco de pruebas para comparar estrategias de memoria (sidecar step1000 frente a listft-step1250) antes de pasar a producción.
- Análisis de imágenes con contexto recordado: combinando mmproj con el estado MemT, el modelo puede describir imágenes y vincularlas a hechos previos del usuario.
- Escenarios creativos o conversacionales sin filtros: la edición uncensored permite estilos de respuesta que el base oficial rechazaría, manteniendo la memoria de personajes o tramas.

## Benchmarks y rendimiento

| Prueba | Configuración | Resultado |
|---|---|---|
| spot-20 (recuerdo de 20 hechos, JA 10 / EN 10) | llama.cpp, MXFP4 + list-ft step-1250, V100 | 14/20 (JA 7/10, EN 7/10) |
| Δswap (ganancia NLL del estado correcto frente a estado intercambiado) | misma configuración | +10,7839 de media; positivo en 20/20 (mín. +0,0107, mediana +11,1077, máx. +19,4598) |
| Concordancia de tokenizador PyTorch vs llama.cpp | misma configuración | 20/20 |
| spot-20 edición base oficial (referencia) | Q5_K_M + step-1450 | 12/20; Δswap +10,6116 |
| Etapa A step 1.000 (PyTorch, NF4) | dev-200 | 63,0%; spot-20 14/20; Δswap +10,6809 (20/20 positivo) |
| Etapa B formato largo | 219 preguntas / 20 episodios | 69,86% global (inicio 65,79% / medio 68,06% / final 76,06%); mixup 19; Δswap +7,3617 |
| Fine-tuning lista step-1250 (PyTorch) | spot-20 | 16/20; Δswap +11,9869 (20/20 positivo) |
| Servido en V100 32GB | base GGUF desde NVMe, --n-cpu-moe 0 | ≈27,8 GiB de VRAM; ≈65–67 tok/s |

## Requisitos de hardware

- VRAM estimada: el GGUF base MXFP4 ocupa 33,03 GB y no cabe entero en una GPU de 32 GB; con --n-cpu-moe 0 el servidor usó ≈27,8 GiB en una V100 de 32 GB.
- GPU recomendadas: A100-80GB para entrenamiento y evaluación pesada; V100 32GB o superiores para inferencia; en GPUs de menor VRAM hay que subir --n-cpu-moe N o bajar -ngl N para descargar parte del modelo a RAM del sistema.
- GPU de consumo: no hay datos publicados de ejecución en RTX 4090 u otras consumer; por el tamaño del GGUF base, requeriría offloading parcial importante.
- Plataforma: solo Linux x86_64 con GPU NVIDIA. No funciona en Windows, macOS ni GPUs AMD.
- Despliegue: exclusivamente llama.cpp con soporte MemT (build distribuido en el repo de la edición base oficial, llama.cpp-qwen4-memt-linux-x64-cuda12.9.zip). No es compatible con vLLM, TGI, Ollama ni llama.cpp estándar.
- Latencia y throughput: ≈65–67 tok/s en V100 32GB con la configuración indicada.
- Estado: fichero de estado MemT de unos 5 MiB que el runtime guarda y recarga; el sidecar ocupa 20,11 MiB y el mmproj 899.283.200 bytes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria persistente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| memt-Qwen4-35b-a3b-uncensored-ja (este) | 35B MoE, ~3B activos | configurable (ejemplo 6.144) | Sí, vía sidecar MemT + fichero de estado | other (no comercial) | GGUF en HF; runtime propio |
| kabe0515/memt-Qwen4-35b-a3b (edición base oficial) | 35B MoE, ~3B activos | no disponible | Sí, vía sidecar MemT | Apache-2.0 | GGUF en HF; runtime propio |
| soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed (base) | 35B MoE, ~3B activos | no disponible | No | no disponible | safetensors en HF |
| Qwen4-35B-A3B estándar | 35B MoE, ~3B activos | no disponible | No | no disponible | safetensors/GGUF en HF |

## Limitaciones y advertencias

- La persistencia depende exclusivamente del fichero de estado: si el runtime no lo guarda y recarga, la memoria no se conserva entre sesiones. No hay commits automáticos en segundo plano.
- Requiere un build específico de llama.cpp con soporte MemT; el llama.cpp estándar no puede cargar los bloques MemT.
- Solo funciona en Linux x86_64 con GPU NVIDIA; no hay soporte para Windows, macOS ni AMD.
- El GGUF base de 33,03 GB no cabe completo en GPUs de 32 GB; en VRAM menor hay que hacer offloading parcial a RAM, con la consiguiente pérdida de velocidad.
- Idiomas limitados a japonés e inglés; el rendimiento en castellano no está evaluado.
- La licencia "other" de esta edición restringe el uso a no comercial, a diferencia de la edición sobre base oficial (Apache-2.0).
- El recuerdo medido no es perfecto: spot-20 obtiene 14/20 en la configuración servida; el modelo puede fallar al recuperar hechos concretos.
- Edición uncensored: el estilo de respuesta puede incluir contenido que el base oficial rechazaría; requiere revisión y políticas de uso en producción.
- El campo de parámetros safetensors del repo (5.268.860) no cuadra con el nombre de 35B y conviene verificarlo antes de planificar despliegues.
- Riesgo de alucinación no cuantificado en la información disponible; los hechos recordados deben tratarse como datos del estado, no como conocimiento verificado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/kabe0515/memt-Qwen4-35b-a3b-uncensored-ja
- Edición sobre base oficial: https://huggingface.co/kabe0515/memt-Qwen4-35b-a3b
- Modelo base: https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed
- Repositorio MemT-Harness: https://github.com/kabedayo/MemT-Harness
