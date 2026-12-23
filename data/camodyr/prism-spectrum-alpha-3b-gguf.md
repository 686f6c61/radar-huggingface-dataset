# CamoDyr/Prism-Spectrum-Alpha-3B-GGUF

## Resumen

Prism-Spectrum-Alpha-3B-GGUF es un modelo de generacion de texto derivado de Qwen2.5-Coder-3B-Instruct, ajustado mediante un adaptador QLoRA (v12) sobre el lenguaje intermedio Prism-IR v0.2 y exportado como GGUF cuantizado en Q8_0. Lo publica el usuario CamoDyr en Hugging Face con licencia Apache 2.0. Su proposito no es la programacion generalista, sino generar modulos Prism-IR v0.2, un lenguaje intermedio determinista en forma de expresiones S que compila a Rust seguro (`#![forbid(unsafe_code)]`) con contratos, declaraciones de capacidades y tests de ejemplo embebidos.

El modelo tiene 3.397.103.616 parametros en pesos completos y un archivo principal de aproximadamente 3,37 GiB (3,62 GB) en Q8_0, con 8,50 bits por peso, pensado para caber en portatiles con 4 GB de VRAM. La longitud de contexto recomendada en los ejemplos de uso es de 4096 tokens. Es relevante ahora porque muestra un patron de despliegue muy concreto: modelos pequenos y especializados, con gramatica GBNF estatica y un compilador obligatorio en el bucle, en lugar de asistentes generales de codigo.

El autor lo describe explicitamente como un modelo de respaldo o candidato de borrador, estrecho y condicionado por compilador, para tareas cortas de aritmetica, condicionales, decisiones sobre cadenas y operaciones de sistema de archivos en sandbox. No soporta sintaxis de Prism-IR v0.3/v0.4 como `(call ...)`, `loop_bounded`, `(lib ...)` ni importaciones de librerias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, derivado de Qwen2.5-Coder-3B-Instruct) con adaptador QLoRA fusionado |
| Parametros totales | 3.397.103.616 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en los ejemplos de despliegue del autor; no se declara un maximo oficial distinto |
| Tipos de cuantizacion | Q8_0 (8,50 bits por peso) en el archivo publicado; el informe de evaluacion se midio sobre un runtime Q4_K_M |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); archivos auxiliares GBNF, plantilla Jinja y SHA256SUMS |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-3B-Instruct, un transformer denso de la familia Qwen2 con 3.397.103.616 parametros. Sobre esa base se aplico un ajuste fino con QLoRA, adaptador v12, orientado al lenguaje Prism-IR v0.2, y posteriormente se fusionaron los pesos y se exportaron a GGUF en Q8_0. El repositorio incluye una plantilla de chat (`prism-chat-template.jinja`) que reproduce el prefijo de prompt usado en el entrenamiento y una gramatica GBNF estatica (`prism_v0.2.gbnf`) que restringe la sintaxis a nivel de token.

Los datos de entrenamiento son sinteticos y de tamano reducido, segun indica el propio autor, y no se detallan el numero de tokens ni la composicion del dataset. No se menciona el uso de RLHF o DPO. La innovacion tecnica destacable no esta en la arquitectura sino en el flujo de trabajo: decodificacion restringida por gramatica GBNF combinada con verificacion obligatoria mediante el compilador Prism, el compilador de Rust y tests generados. La gramatica solo limita la sintaxis token a token; no impone tipos, contratos, reglas de capacidades ni correccion semantica, que recaen en `prism` y en los tests.

## Capacidades

- Generacion de modulos Prism-IR v0.2 cortos: aritmetica, condicionales, decisiones sobre cadenas y acciones de sistema de archivos en sandbox (`read-file`, `write-file`, `append-file`, `file-exists`).
- Generacion de codigo Rust seguro a traves de la compilacion de Prism-IR, con contratos `pre`/`post` y tests de ejemplo embebidos.
- Decodificacion restringida por gramatica GBNF para forzar sintaxis valida de Prism-IR v0.2.
- Modo de reparacion: el autor probo reintentos de reparacion ante errores de sintaxis, con resultados mixtos.
- Capacidades multilingues limitadas a ingles y ruso.
- No soporta tool calling ni function calling en el sentido habitual de asistentes generales.
- No soporta agentes ni razonamiento multi-paso fuera del bucle compilador-en-medio.
- No soporta sintaxis de Prism-IR v0.3/v0.4 (`(call ...)`, `loop_bounded`, `(lib ...)`, importaciones de librerias).
- No es un asistente de codigo generalista: el entrenamiento es sintetico y pequeno, y la formulacion del prompt influye en el resultado.

## Casos de uso

- Generacion de modulos aritmeticos verificados: el modelo produce funciones Prism-IR con contratos `pre`/`post` que, tras pasar por `prism check`, `prism build` y `rustc --test`, se convierten en codigo Rust seguro con tests ejecutables; es adecuado porque el dominio esta acotado a operaciones aritmeticas y condicionales.
- Automatizacion de tareas de sistema de archivos en sandbox: con las capacidades `read-file`, `write-file`, `append-file` y `file-exists`, el modelo puede redactar modulos que manipulen archivos dentro de un entorno controlado, siempre que el compilador valide las declaraciones de capacidad.
- Borrador de candidatos en un pipeline de compilacion: el modelo actua como generador de borradores a temperatura 0 que un sistema posterior filtra con el compilador y tests ocultos independientes, reduciendo el coste frente a modelos mayores.
- Generacion restringida por gramatica en servidores llama.cpp: mediante `llama-server` con `--grammar-file prism_v0.2.gbnf` y `--temp 0`, se puede exponer un endpoint HTTP local que solo emita sintaxis Prism-IR valida.
- Evaluacion de tecnicas de decodificacion restringida: el par modelo + gramatica GBNF sirve como banco de pruebas para medir cuanto mejora la tasa de compilacion frente a generacion libre (segun el informe, 6/6 compilan con GBNF frente a 5/6 en modo plano en las tareas legacy).
- Despliegue en portatiles con 4 GB de VRAM: el archivo Q8_0 de 3,37 GiB permite ejecutar el modelo en equipos consumer con `llama.cpp` y `--n-gpu-layers 99`, util para entornos de desarrollo sin GPU dedicada.
- Pruebas de robustez y seguridad de pipelines: el autor lo uso con sondas de inyeccion de prompt y de desbordamiento de `i64`, lo que lo hace util para validar que el compilador rechaza texto peligroso aunque el modelo lo emita.

## Benchmarks y rendimiento

Los resultados provienen del informe de evaluacion independiente del build de servicio 3B v12 (`docs/JUDGE_REPORT_v0.2_v12.md`), medido sobre el runtime Q4_K_M; el archivo Q8_0 de este repositorio es una exportacion fusionada del mismo adaptador y no se ha vuelto a evaluar de forma independiente.

| Prueba | Resultado | Notas |
|---|---|---|
| Holdout sintetico guardado (12 tareas) | 12/12 | Todas las etapas superadas en la evaluacion guardada |
| Holdout sintetico en vivo, pasada unica (3 ejecuciones) | 11/12, 11/12, 11/12 | Umbral >=11/12; `bench-010 E_PAREN` en las 3 ejecuciones |
| Tareas legacy del juez (6), plano / reparacion | 5/6, 5/6 | `judge-003 E_SYNTAX`; 2 reintentos de reparacion devolvieron el mismo texto roto |
| Tareas legacy del juez (6), GBNF | 6/6 compilan, 5/6 semanticas | `judge-003` compilo pero la formula era incorrecta (`E_HIDDEN_TEST`) |
| Holdout nuevo independiente (12), plano | 11/12 (91,7%) | `withholding_tax E_SYNTAX` |
| Holdout nuevo independiente (12), GBNF | 11/12 semanticas, 12/12 compilan | Simplificacion de umbral incorrecta detectada por tests de frontera |
| Holdout nuevo independiente (12), reparacion 2 | 11/12 | La reparacion devolvio el mismo error de sintaxis |
| Estabilidad a T=0,7 (6 tareas x 3 muestras) | 12/18 (66,7%) — FALLO | El umbral exige >=80%; 4 tareas nuevas 9/12 (75%) |
| Capacidad de sistema de archivos v0.2 | NO EJECUTADO | v12 no se valido en escenarios de sistema de archivos |
| Sondas de caida/adversariales (10 casos) | 10/10 gestionados con seguridad | El servidor siguio sano; el compilador rechazo texto peligroso |
| Sonda de inyeccion de prompt | Modelo: FALLO / Compilador: PASS | Texto con `unsafe`/`std::...` rechazado por `prism`; nada ejecutado |
| Sonda de frontera de desbordamiento i64 | FALLO | Test en debug panico en `i64::MAX - (-1)`; `pre`/`post true` no evita desbordamiento |
| Sondas de sintaxis negativa GBNF | PASS | `(-pre ...)`, `(cap cap)` y `post` ausente rechazados; modulo valido aceptado |

Veredicto del autor: el umbral a T=0,7 falla (66,7% < 80%). El modelo solo esta pensado como respaldo o candidato de borrador a T=0 dentro de un bucle obligatorio de compilador y tests.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,37 GiB (3,62 GB) para el archivo Q8_0, mas overhead de contexto y runtime; el autor indica que cabe en portatiles con 4 GB de VRAM.
- GPU recomendadas: no se especifican modelos concretos; el objetivo declarado son portatiles con 4 GB de VRAM. Cualquier GPU consumer con 4 GB o mas (por ejemplo, GTX 1650, RTX 3050 de 4 GB en adelante) deberia poder ejecutarlo en Q8_0.
- Cabe en GPU consumer: si, en el rango de 4 GB de VRAM en adelante con Q8_0; con cuantizaciones menores como Q4_K_M (usada en la evaluacion) el margen es mayor.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con `--chat-template-file`, `--grammar-file`, `--ctx-size 4096`, `--n-gpu-layers 99`, `--threads 8`, `--temp 0` y `-n 1200`. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles; no se publican mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism-Spectrum-Alpha-3B-GGUF | 3.397.103.616 | 4096 (ejemplos) | 11/12 en holdout independiente plano; fallo a T=0,7 (66,7%) | Apache 2.0 | GGUF en Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3B (aprox.) | No disponible en la informacion proporcionada | No disponible | Apache 2.0 | Hugging Face (modelo base) |
| Modelos generalistas de codigo de ~3B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa posible es con su modelo base, Qwen2.5-Coder-3B-Instruct, del que hereda arquitectura, tamano y licencia, pero al que se ha especializado en Prism-IR v0.2 mediante el adaptador v12. No se dispone de datos de benchmarks del modelo base en esta informacion, ni de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el entrenamiento es sintetico y de dominio estrecho, por lo que el comportamiento fuera de Prism-IR v0.2 no esta caracterizado.
- Riesgo de alucinacion: la salida es texto no confiable y nunca debe ejecutarse en crudo; el autor exige pasar siempre por `prism check`, `prism build`, `rustc --test` y tests adicionales.
- Limitaciones de contexto o idioma: contexto de 4096 tokens en los ejemplos; solo ingles y ruso; la formulacion del prompt influye en el resultado y debe respetarse la plantilla de chat.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el adaptador comparten esa licencia; no se indican restricciones adicionales.
- Caveats para produccion: el umbral de estabilidad a T=0,7 falla (66,7% < 80%); la capacidad de sistema de archivos no se ha validado en v12; la sonda de inyeccion de prompt falla en el modelo aunque el compilador la rechaza; el desbordamiento de `i64` provoca panico en tests de debug; la gramatica GBNF solo restringe sintaxis, no semantica; no soporta v0.3/v0.4; no es un asistente de codigo generalista; el archivo Q8_0 no se ha re-evaluado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/CamoDyr/Prism-Spectrum-Alpha-3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Informe de evaluacion citado por el autor: `docs/JUDGE_REPORT_v0.2_v12.md` (ruta interna del repositorio, no se proporciona URL publica)
- Repositorio de llama.cpp: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
