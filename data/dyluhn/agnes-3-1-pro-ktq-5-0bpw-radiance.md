# Dyluhn/Agnes-3.1-Pro-KTQ-5.0bpw-radiance

## Resumen

Agnes 3.1 Pro KTQ 5.0 bpw (radiance) es una cuantizacion de tercera parte del modelo multimodal Agnes-AI/Agnes-3.1-Pro, publicada por el usuario Dyluhn. Se distribuye como contenedor `.rad` para el runtime Radiance 2.13.0 y emplea el metodo de cuantizacion KTQ en su variante K5 (codebook `mad`) para comprimir un modelo de arquitectura MoE con mezcla de atencion y SSM hasta 5,0434 bits por peso en los expertos enrutados.

El paquete completo ocupa 158,87 GiB e incluye 198.132 billones de parametros: 140,929 B en los 28.672 expertos enrutados de las 56 capas, 3,428 B en el tronco denso, 0,855 B en componentes protegidos (HyperConn, QSA, routers y normalizaciones), 0,449 B en una torre de vision de 27 bloques y una tabla n-gram PLE de 51,2 B almacenada sin perdidas. La cuantizacion se ha calibrado con 524.288 tokens en formato Agnes y se ha validado frente al BF16 oficial con una perplexity de 8,1586 frente a 8,1629.

Su relevancia radica en que permite servir un modelo de casi 200 B de parametros con contexto de 262.144 tokens en dos GPU de consumo profesional de 32 GB (Radeon AI PRO R9700, arquitectura `gfx1201`) apoyandose en 123 GiB de RAM del sistema para la tabla n-gram, que se sirve desde la cache de paginas del sistema operativo sin ocupar VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con tronco hibrido atencion + SSM (`ssm_inz`, `ssm_out`), QSA, HyperConn y torre de vision ViT de 27 bloques |
| Parametros totales | 198,132 B (146,931 B excluyendo la tabla n-gram PLE) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurado con `max-model-len: 262144`) |
| Tipos de cuantizacion | KTQ K5 (`mad` codebook) a 5,0434 bpw en expertos enrutados; `fwht128` rotado i8 en tronco denso; BF16/F32 en tronco protegido, embeddings, `lm_head` y torre de vision; `ktq_eblock` sin perdidas en tabla n-gram PLE |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-1.0 (campo `license: other`) |
| Formato de pesos | Contenedor `.rad` (Radiance 2.13.0), 170.585.456.640 bytes (158,87 GiB) |

## Arquitectura y entrenamiento

El modelo base Agnes-AI/Agnes-3.1-Pro combina un tronco hibrido con atencion y capas SSM, componentes QSA y HyperConn, 56 capas con 28.672 expertos enrutados (86.016 matrices logicas) y una torre de vision de 27 bloques para entrada de imagen y texto. El paquete cuantizado conserva en BF16/F32 el `output.weight`, `token_embd.weight`, los pesos de mezcla HyperConn, los pesos del indexador QSA, las routers, las normalizaciones y toda la torre de vision (0,449 B / 0,84 GiB). El tronco denso (`attn_*`, `ssm_inz`, `ssm_out`, `shexp`, `ple_key/value`) se cuantiza con i8 rotado `fwht128` a 8,1239 bpw.

La cuantizacion K5 se aplica de forma secuencial capa por capa sobre los 28.672 expertos enrutados, usando 524.288 tokens de calibracion en formato Agnes (256 secuencias de 2048 tokens: 96 conversaciones multi-turno con etiquetas think y `tool_call` mas 160 documentos diversos de codigo, matematicas, ciencia y web). Emplea hessianos de Bayes empirico con `eps=0.01` y hessianos de proyeccion descendente sobre la salida Z decodificada calculados a traves de los expertos `gate`/`up` ya cuantizados. La paridad verificada con `libktqdec.so` en C99 es de 2,05e-4 en las 56 capas, con un error relativo de Frobenius medio del 4,08 % en `gate_up` y del 3,79 % en `down`. La tabla n-gram PLE de 51,2 B se comprime sin perdidas de 95,37 GiB a 68,01 GiB con error de reconstruccion 0,000e+00. La plantilla de chat se ha modificado para eliminar el bloque `forced_system` restrictivo de Agnes y adoptar la plantilla Jinja estandar de Qwen4 (9.004 bytes), conservando las etiquetas think y `tool_call`.

## Capacidades

- Generacion de texto y razonamiento profundo con modo de pensamiento extensible (etiquetas think; cadenas de hasta 8.192 tokens de razonamiento en los casos documentados).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text` con torre de vision ViT de 27 bloques).
- Razonamiento matematico: en la evaluacion del autor resuelve integrales de contorno, ecuaciones de congruencia como `7^(7^7) mod 1000`, exponentes de Burnside en cubos quiralicos y correlaciones de cadenas de Ising periodicas de 4 espines con cadenas de 7.218 tokens.
- Generacion de codigo ejecutable: implementaciones de seguridad de commits Raft, entrenadores y codificadores BPE y correccion de bugs MVCC verificadas contra suites de tests unitarios.
- Llamada a herramientas y agentes multi-paso: ejecucion de un agente bancario de 5 pasos con paginacion por cursor mediante `tool_call`.
- Contexto largo: recuperacion multi-salto tipo needle con 11,5K tokens en 25,8 s.
- Abstencion ante documentos fabricados (1 de 2 casos de anti-alucinacion pasados; en el otro agoto el tope de pensamiento sin emitir contenido).
- Idiomas: ingles y chino (en, zh); sin soporte declarado de castellano.

## Casos de uso

- Agentes de atencion al cliente con historial extenso: la ventana de 262.144 tokens permite mantener conversaciones multi-turno muy largas y adjuntar documentacion de soporte sin recortar el contexto.
- Automatizacion de operaciones bancarias o back-office mediante agentes: el soporte de `tool_call` con paginacion por cursor y llamadas encadenadas permite flujos multi-paso como el agente bancario de 5 pasos validado por el autor.
- Revision y correccion de codigo en pipelines de integracion continua: su capacidad para generar codigo ejecutable y razonar sobre invariantes (seguridad de commits, concurrencia MVCC) permite automatizar tests y parches con verificacion frente a suites unitarias.
- Analisis documental multimodal: el pipeline imagetext-to-text con torre ViT permite extraer informacion de capturas, diagramas o figuras academicas combinadas con texto.
- Investigacion matematica asistida: razonamiento de cadena larga con integracion de herramientas para problemas de teoria de numeros, algebra y fisica estadistica.
- Recuperacion sobre corpus tecnicos extensos: el contexto de 262K tokens posibilita tareas needle-in-a-haystack sobre manuales o repositorios completos, con latencia medida de 25,8 s para un needle multi-salto de 11,5K tokens.
- Generacion literaria controlada: con temperatura 1,0 y plantilla limpia Qwen4 permite fijar prompts de sistema propios, como demuestra la prueba de prosa de 895 palabras sin cliches prohibidos ni marcas de corrupcion.

## Benchmarks y rendimiento

Evaluacion de calidad frente al BF16 oficial sobre 32.752 tokens retenidos (`16 × 2048`, vocabulario completo de 248.320 tokens, medido en CUDA extremo a extremo):

| Metrica | BF16 oficial | KTQ-K5 | Delta / acuerdo |
|---|---:|---:|---:|
| Perplexity (PPL) | 8,1629 | 8,1586 | -0,0043 (0,99947x) |
| NLL medio | 2,0996 | 2,0991 | -0,0005 |
| KLD medio / mediano | — | 0,0938 / 0,0028 | p95 0,3620, p99 1,7575 |
| Acuerdo top-1 / top-5 | — | 92,47 % / 98,94 % | — |

Validacion en vivo sobre dos Radeon AI PRO R9700 (`tp: 2`, `tp-wire: wht6`, `kv-cache-dtype: i8`, `max-model-len: 262144`), subconjunto de 16 tareas:

| Categoria | Resultado |
|---|---:|
| Ciencia perturbada y nivel PhD | 3/3 |
| Matematicas estilo HLE | 5/5 |
| Codigo SWE ejecutado | 3/3 |
| Llamada a herramientas multi-paso | 1/1 |
| Contexto largo y prosa a T=1,0 | 2/2 |
| Anti-alucinacion | 1/2 |
| Total | 15/16 (15/15 en tareas completadas dentro de `max_tokens`) |

## Requisitos de hardware

- VRAM estimada: el autor no publica una cifra agregada de VRAM, pero el despliegue de referencia usa dos GPU de 32 GB (64 GB totales) con `tp: 2`; los tensores de modelo excluyendo la tabla n-gram ocupan 90,78 GiB en disco, y la tabla n-gram (68,01 GiB) se sirve desde la cache de paginas del sistema operativo con 0 B de VRAM y 0 B de RAM fijada.
- GPU recomendadas: dos Radeon AI PRO R9700 de 32 GB (arquitectura `gfx1201`) con 123+ GiB de RAM del sistema, configuracion validada por el autor.
- GPU de consumo: no cabe en una unica GPU de consumo; requiere el reparto TP=2 sobre las dos R9700 o hardware equivalente con VRAM total suficiente.
- Opciones de despliegue: Radiance 2.13.0 con el parche `radiance-ktq` recompilado con `source/ktq.diff` (necesario para las tablas PLE `ktq_eblock` sin perdidas y el sharding TP=2 alineado a 128 del experto compartido de ancho 640, repartido como 384 + 256). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: recuperacion needle multi-salto de 11,5K tokens en 25,8 s; cadena de razonamiento de 7.218 tokens en la tarea de Ising; el resto de metricas de throughput no estan disponibles.

## Comparativa con modelos similares

| Aspecto | Agnes 3.1 Pro KTQ-K5 (radiance) | Agnes-AI/Agnes-3.1-Pro (BF16 original) | Otros modelos comparables |
|---|---|---|---|
| Parametros totales | 198,132 B | no disponible en esta informacion | no disponible |
| Almacenamiento | 158,87 GiB | no disponible | no disponible |
| Formato | Contenedor `.rad` (Radiance 2.13.0) | pesos BF16 (formato exacto no disponible) | no disponible |
| Bits por peso | 6,8878 (incluyendo tabla n-gram); 5,0434 en expertos | no disponible | no disponible |
| Licencia | qwen-community-1.0 | no disponible | no disponible |
| PPL retenida | 8,1586 | 8,1629 | no disponible |
| Hardware objetivo | dos Radeon AI PRO R9700 + 123 GiB RAM | no disponible | no disponible |

El modelo cumple el contexto de la familia Qwen 4 (etiqueta `qwen4` y plantilla Jinja de Qwen4), pero no se proporcionan datos de benchmarks de modelos alternativos que permitan una comparativa numerica.

## Limitaciones y advertencias

- Solo soporta ingles y chino (tags `en`, `zh`); no hay soporte declarado para castellano.
- Licencia `qwen-community-1.0` (marcada como `other` en el campo estandar): deben revisarse las restricciones de uso comercial antes de desplegar en produccion.
- El despliegue exige recompilar el modulo `qwen4_ktq.so` de `keptn42/radiance-ktq` aplicando `source/ktq.diff`; sin ese parche no funcionan las tablas PLE `ktq_eblock` ni el sharding TP=2.
- La plantilla de chat del modelo base incluye un bloque `forced_system` restrictivo; este paquete lo elimina, lo que cambia el comportamiento frente al original y puede invalidar evaluaciones hechas contra el BF16 sin adaptar prompts.
- En anti-alucinacion, 1 de 2 casos fallo: ante un articulo de teoria de grafos fabricado, el modelo agoto su tope de 8.192 tokens de pensamiento sin emitir respuesta (`content == ""`). El BF16 consumio 6.594 tokens de pensamiento en el mismo prompt.
- La cuantizacion introduce un error relativo de Frobenius medio del 4,08 % en `gate_up` y del 3,79 % en `down`, con acuerdo top-1 del 92,47 %, por lo que existe divergencia frente al BF16 en un 7,5 % de predicciones.
- Dependencia fuerte del sistema de ficheros: la tabla n-gram de 68,01 GiB se sirve desde la cache de paginas, de modo que el rendimiento depende de la RAM del host (123+ GiB) y de la politica de cache del sistema operativo.
- Los resultados del autor proceden de un unico hardware (dos R9700 `gfx1201`) y de un subconjunto de 16 tareas; el rendimiento en otras configuraciones no esta documentado.
- El repositorio no registra descargas ni likes y la model card no documenta sesgos especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dyluhn/Agnes-3.1-Pro-KTQ-5.0bpw-radiance
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Runtime Radiance: https://huggingface.co/StillDeadcode
- Extension KTQ para Radiance: https://codeberg.org/keptn42/radiance-ktq
- Parche KTQ incluido en el repositorio: `source/ktq.diff`
- Licencia declarada: fichero `LICENSE` del repositorio (qwen-community-1.0)
