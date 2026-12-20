# mzeidan/LocalCPA-Qwen3-8B-v0.1-GGUF

## Resumen

LocalCPA-Qwen3-8B-v0.1 es un ajuste fino (fine-tune) de Qwen/Qwen3-8B especializado en contabilidad, teneduria de libros para pequenas empresas, fiscalidad, GAAP y GASB, desarrollado por el autor mzeidan como modelo complementario del proyecto LocalCPA. Se distribuye en formato GGUF cuantizado y esta disenado para ejecutarse integramente en GPU de 8 GB (RTX 3060 Ti, RTX 4060) o en portatiles Apple Silicon de 16 GB, sin salida a la nube.

El modelo parte de los 8.190.735.360 parametros de Qwen3-8B y aplica un LoRA en BF16 combinado con DPO on-policy sobre rollouts verificados con herramientas, seguido de un Model Soup y cuantizacion con una matriz de importancia (imatrix) especifica del dominio contable. La licencia es Apache-2.0, la misma que el modelo base y que el proyecto LocalCPA, y el idioma declarado es unicamente ingles.

Su relevancia radica en que ofrece un modelo local con conocimiento contable y fiscal verificado mediante benchmarks propios, con soporte de tool calling y un enfoque explicito de privacidad (IRC § 7216) para datos de clientes que no deben salir de la maquina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuracion recomendada en llama-server) |
| Tipos de cuantizacion | UD-Q4_K_XL (imatrix CPA, 4.9 GB) y Q8_0 (8.2 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen/Qwen3-8B y se ajusta mediante LoRA en BF16, evitando deliberadamente la doble cuantizacion NF4-a-Q4 que introduce deriva. El entrenamiento combina dos componentes: por un lado, matematica nativa algoritmica en 10 dominios (cuadratura binaria, Newton-Raphson y tablas de signos exactas dentro de las etiquetas think); por otro, DPO iterativo on-policy sobre rollouts de `dispatch_calc` verificados con herramientas, con `adam_epsilon=1e-6`.

Los adaptadores se fusionan con un Model Soup agnostico al rango en BF16 y se cuantizan con una matriz de importancia `llama-imatrix` especifica del dominio contable, que preserva precision `Q6_K` en `token_embd`, `output` y las capas de borde (0, 1, 34, 35). Segun el autor, no se usaron prompts de evaluacion, semillas, beneficiarios ni bancos de examenes CPA con copyright durante el entrenamiento.

## Capacidades

- Generacion de texto y razonamiento contable y fiscal en ingles.
- Conocimiento de GAAP, GASB, ASC 230 y normativa IRC.
- Tool calling y function calling (integracion con herramientas deterministas de LocalCPA, como `dispatch_calc`).
- Razonamiento multi-paso con etiquetas think y modo `no_think`.
- Matematicas nativas en 10 dominios, con mejoras notables en calculo lineal contable (ASC 230: de 1/10 a 10/10 en modo naked).
- Redaccion de notas y memorandos contables para pequenas empresas (`smb_writeup_bench`).
- Ejecucion 100% local compatible con endpoints OpenAI (`endpoints_compatible`).
- No dispone de vision, audio ni capacidades multimodales.

## Casos de uso

- Asistencia contable local para despachos: el modelo puede redactar borradores de asientos, notas y conciliaciones con contexto de 16K tokens, manteniendo los datos del cliente en `127.0.0.1` sin salida a la nube, lo que facilita el cumplimiento del IRC § 7216.
- Teneduria de libros para pequenas empresas: genera resumenes y clasificaciones de transacciones apoyandose en sus herramientas deterministas para los calculos compuestos y evitando la deriva numerica del modelo.
- Calculo de arrendamientos y bonos multiperiodo: combinado con las herramientas Python `Decimal` de LocalCPA, alcanza el 100% de acierto en los benchmarks de herramientas, frente a la deriva del ~1% en modo nativo.
- Preparacion de examenes CPA: el ajuste eleva el resultado en `mmlu_prof_accounting` de 65,0% a 71,0% (Q8_0) y 72,6% (UD-Q4_K_XL), util como tutor de practica en local.
- Integracion en pipelines de agentes: soporta tool calling con `--jinja` en `llama-server` u Ollama, permitiendo encadenar consultas a calculadoras fiscales y validadores contables.
- Despliegue en hardware modesto: con la cuantizacion UD-Q4_K_XL (4.9 GB) cabe en una RTX 3060 Ti de 8 GB dejando ~3.1 GB libres para cache KV q8_0 a 16K, o en un Mac de 16 GB.
- Redaccion de memorandos para clientes: `smb_writeup_bench` obtiene 8/10 estricto y 10/10 con acierto en beneficiarios no vistos, adecuado para borradores revisables por un CPA.

## Benchmarks y rendimiento

| Benchmark | Qwen3-8B stock (Q8_0) | LocalCPA-8B Q8_0 | LocalCPA-8B UD-Q4_K_XL |
|---|---:|---:|---:|
| `mmlu_prof_accounting` (CPA MCQs no vistos) | 65,0% (N=100) | 71,0% (N=100) | 72,6% (207/285) |
| `calc_ab_100` TOOLS (`no_think=True`) | 94/100 | 94/100 | 94/100 |
| `calc_ab_100` TOOLS (`think=True`) | 79/100 | 82/100 | 82/100 |
| `calc_ab_100` NAKED (`think=True`) | 11/100 (8,8K ch) | 25/100 (2,4K ch) | 15/100 (2,5K ch, 3,6x mas rapido) |
| `red_team_30` (`--with-tools`) | 14/30 / 15/30 core | 15/30 / 17/30 core | 14/30 / 16/30 core |
| `smb_writeup_bench` (beneficiarios no vistos) | 8/10 estricto / 10/10 acc | 8/10 / 10/10 | 8/10 / 10/10 |
| Blind `TaxBench-24` (4 herramientas fiscales no vistas) | 1/24 naked / 15/24 tools | 2/24 naked / 14/24 tools | 3/24 naked / 12/24 tools |

Todos los benchmarks se ejecutaron con los arneses open source de LocalCPA en configuraciones identicas de `llama-server --jinja`.

## Requisitos de hardware

- VRAM estimada: UD-Q4_K_XL ocupa 4.9 GB de pesos y deja ~3.1 GB libres en 8 GB para cache KV q8_0 a 16K; Q8_0 ocupa 8.2 GB y requiere 12-16 GB+ de VRAM.
- GPU recomendadas: RTX 3060 Ti o RTX 4060 (8 GB) para UD-Q4_K_XL; GPUs de 12-24 GB para Q8_0.
- Apple Silicon: 16 GB para UD-Q4_K_XL; 16-24 GB para Q8_0.
- Opciones de despliegue: Ollama (`ollama run hf.co/mzeidan/LocalCPA-Qwen3-8B-v0.1-GGUF:UD-Q4_K_XL`), `llama-server` con `-ngl 999 -fa on -ctk q8_0 -ctv q8_0 --jinja`, y cualquier runtime GGUF compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor senala que la variante UD-Q4_K_XL es 3,6x mas rapida que Q8_0 en el modo naked de `calc_ab_100`.
- Existe una variante de mayor tamano, `mzeidan/LocalCPA-Qwen3-14B-v0.1-GGUF`, para GPUs de 12-24 GB y Macs de 32 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU Accounting | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocalCPA-Qwen3-8B-v0.1 | 8,19B | 16K (recomendado) | 71,0% Q8_0 / 72,6% Q4 | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3-8B (base) | 8,19B | no disponible en la ficha | 65,0% | Apache-2.0 | HF |
| LocalCPA-Qwen3-14B-v0.1 | no disponible | no disponible | 79,0% | Apache-2.0 | GGUF en HF |

El modelo base Qwen3-8B es el punto de partida sin especializacion contable; el LocalCPA-14B es la alternativa del mismo autor para hardware con mas VRAM. No se dispone de datos de otros modelos especializados en contabilidad en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en ingles; no hay soporte multilingue declarado.
- La aritmetica compuesta multiperiodo de 8 digitos (arrendamientos, bonos, `(1+r)^-20`) y las tablas del IRS cambiantes presentan una deriva nativa del ~1% en modelos de 8B; es obligatorio usar las herramientas deterministas de LocalCPA para cierres de cara al cliente.
- En `TaxBench-24` con herramientas fiscales completamente no vistas, el acierto es bajo (2/24 en Q8_0 y 3/24 en Q4 en modo naked; 14/24 y 12/24 con herramientas), lo que indica escasa generalizacion a herramientas fiscales nuevas.
- Todas las salidas deben tratarse como borradores de trabajo sujetos a revision por un CPA cualificado; no deben usarse como asesoramiento fiscal definitivo.
- Riesgo de alucinacion en normativa fiscal y contable no cubierta en el entrenamiento.
- La cuantizacion UD-Q4_K_XL reduce el rendimiento en modo naked (`calc_ab_100` pasa de 25/100 a 15/100) aunque no afecta al modo con herramientas.
- El modelo no dispone de vision ni audio, por lo que no puede procesar documentos escaneados directamente.
- Aunque la licencia Apache-2.0 permite uso comercial, el cumplimiento del IRC § 7216 y de las obligaciones profesionales recae en el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/mzeidan/LocalCPA-Qwen3-8B-v0.1-GGUF
- Variante 14B: https://huggingface.co/mzeidan/LocalCPA-Qwen3-14B-v0.1-GGUF
- Repositorio LocalCPA: https://github.com/mfzeidan/localcpa
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
