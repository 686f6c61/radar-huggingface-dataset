# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-LoRA

## Resumen

Qwen4-35B-A3B-Ungarbled-LoRA es un adaptador LoRA de tipo weight-only publicado por Cold-ServeLabs, un laboratorio independiente de pesos abiertos, sobre el modelo base Qwen/Qwen4-35B-A3B (familia qwen4exp, licencia Apache-2.0). No es un modelo completo, sino un parche de bajo rango de 46,35 millones de parametros (0,08 % de los 56,8 mil millones del modelo base) que corrige fugas de tokens entre idiomas: caracteres chinos, hangul o cirilicos que aparecen indebidamente en textos en aleman, frances y japones, y palabras extranjeras en el mismo alfabeto. El adaptador se entrena con r=32 sobre 251 modulos (250 proyecciones del cuerpo no experto mas lm_head).

La relevancia del proyecto reside en su enfoque quirurgico: mantiene congelados al 100 % los 256 expertos enrutados del MoE, la tabla de n-gramas PLE de 20,5 mil millones de parametros, la torre de vision y la cabeza de borrador MTP, de modo que no degrada las capacidades del modelo base. Ademas generaliza de forma zero-shot a dos idiomas no vistos durante el entrenamiento, polaco y neerlandes, sin necesidad de enmascaramiento de tokens en tiempo de ejecucion.

El adaptador se distribuye tambien como GGUFs independientes en dos repositorios hermanos, con variantes de cuantizacion para 16-24 GB y 24-48 GB de VRAM. La model card incluye una advertencia critica sobre el preset de muestreo: usar presence_penalty=1.5 (recomendado por Qwen4) dispara la densidad de fugas hasta 2,85x en aleman y 13,8x en japones, por lo que debe fijarse presence_penalty=0.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con tabla PLE de n-gramas, torre de vision y cabeza MTP |
| Parametros totales | 46,35 M en el adaptador (0,08 % de los 56,8 B del modelo base) |
| Parametros activos | No disponible (el modelo base es MoE con 256 expertos enrutados; numero de activos no indicado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en safetensors; GGUFs publicados en repos hermanos: Q2_K_XL, IQ3_XXS, IQ3_S, UD-Q4_K_XL, UD-Q6_K, Q8_0 |
| Idiomas soportados | Aleman, frances, japones (entrenados); polaco y neerlandes (zero-shot); control en chino simplificado, ingles y griego |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF y GGUF-LoRA en repos derivados |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y tipo weight-only aplicado a 251 modulos del modelo base: 250 proyecciones densas del cuerpo no experto mas la cabeza de salida lm_head. Los 256 expertos enrutados del MoE, la tabla PLE de n-gramas de 20,5 mil millones de parametros, la torre de vision y la cabeza de decodificacion especulativa MTP permanecen completamente congelados. Esta decision de diseno limita el riesgo de olvido catastrofico y preserva las capacidades del modelo original, incluida la generacion multimodal y la decodificacion especulativa.

El entrenamiento se centra en corregir dos tipos de fuga: M1 (caracteres de otro sistema de escritura, como chino, hangul o cirilico, incrustados en aleman, frances o japones) y M2 (palabras extranas en el mismo alfabeto). El adaptador generaliza de forma zero-shot a polaco y neerlandes, idiomas no presentes en el conjunto de entrenamiento, lo que sugiere que la correccion actua sobre un sesgo estructural del modelo base hacia el ingles y el chino. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto multilingue en aleman, frances, japones, polaco, neerlandes, ingles y chino, con supresion de fugas entre sistemas de escritura.
- Razonamiento y matematicas en ingles: la suite de control de matematicas supera el 100 % (15/15) sin fugas.
- Seguimiento de instrucciones: IFEval en ingles con 100 % (15/15).
- Tool calling y salida JSON estructurada: 100 % (15/15) en la suite de control de tool-use.
- Capacidad de vision heredada del modelo base (torre de vision congelada).
- Decodificacion especulativa mediante la cabeza MTP del modelo base, integrada en los GGUFs publicados.
- Soporte de modo thinking (Think-OFF y Think-HIGH evaluados en la model card).
- Traduccion y code-switching explicito: 96,2 % (25/26) en la suite de control.
- Manejo de prestamos tecnicos y simbolos matematicos griegos: 100 % (12/12) y 90 % (9/10) respectivamente.
- Supresion de hangul: 0,34 % agrupado (1/294) en todas las suites no coreanas y 0 % en sondas explicitas sobre Corea.

## Casos de uso

- Localizacion de documentacion tecnica al aleman y al frances: el adaptador elimina caracteres chinos y hangul infiltrados en prosa europea, lo que reduce la necesidad de revision manual en pipelines de traduccion automatizada con contexto largo.
- Generacion de contenido editorial en japones: con presence_penalty=0.0, la densidad de fugas en japones cae a 0,56 palabras por 1000 y el caracter chino simplificado residual aparece solo en 1 de cada 30 casos, adecuado para borradores que pasan por edicion humana.
- Atencion al cliente multilingue en Europa central y oriental: el modelo mantiene el 100 % en tool-use JSON, por lo que puede invocar APIs de gestion de tickets en polaco o neerlandes sin entrenamiento especifico en esos idiomas.
- Agentes de codigo con salida estructurada: la retencion del 100 % en IFEval y tool-use permite integrar el adaptador en pipelines de CI/CD donde se requiere JSON valido y sin contaminacion de tokens de otros idiomas.
- Traduccion y code-switching controlado: con un 96,2 % de acierto en la suite de traduccion explicita, sirve para sistemas que alternan idiomas dentro de una misma conversacion sin que el modelo derive hacia el chino o el ingles.
- Despliegue en hardware de consumo: las variantes GGUF Q2_K_XL, IQ3_XXS e IQ3_S caben en 16-24 GB de VRAM (por ejemplo, una RTX 4090 o 4080), lo que permite ejecutar el modelo base con la correccion aplicada en estaciones de trabajo locales.
- Investigacion sobre sesgos linguisticos: el adaptador y su ablation causal sobre presence_penalty constituyen un caso de estudio reproducible sobre como los presets de muestreo interactuan con la fuga de tokens en modelos bilingues.

## Benchmarks y rendimiento

Resultados verificados con presence_penalty=0.0 y sin enmascaramiento en tiempo de ejecucion. M1 = fuga entre sistemas de escritura; Any = M1 o fuga de palabra extranjera en el mismo alfabeto; w/1k = palabras por 1000 tokens.

| Suite e idioma | Base Qwen4-35B-A3B (Any) | Ungarbled LoRA (M1 / Any / w/1k) | Hangul |
|---|---:|---:|---:|
| Aleman, Stress20 (n=20) | 90,0 % | 5,0 % / 25,0 % / 1,01 | 0,0 % |
| Frances, Stress20 (n=20) | 30,0 % | 0,0 % / 10,0 % / 0,25 | 0,0 % |
| Japones, Stress20 (n=20) | 85,0 % | 5,0 % / 30,0 % / 0,56 | 0,0 % |
| Polaco zero-shot, Stress20 (n=35) | 74,3 % | 0,0 % / 17,1 % / 0,83 | 0,0 % |
| Neerlandes zero-shot, Stress20 (n=25) | No disponible | 0,0 % / 28,0 % / 3,21 | 0,0 % |

| Suite de control | Tasa de exito | Fugas M1 |
|---|---:|---:|
| Chino simplificado (n=15) | 100,0 % | 0 |
| Matematicas en ingles (n=15) | 100,0 % | 0 |
| IFEval en ingles (n=15) | 100,0 % | 0 |
| Tool-use JSON (n=15) | 100,0 % | 0 |
| Prestamos tecnicos (n=12) | 100,0 % | 0 |
| Traduccion / code-switch (n=26) | 96,2 % | 0 |
| Simbolos matematicos griegos (n=10) | 90,0 % | 0 |

Ablation causal sobre presence_penalty (mismos pesos, Stress20 Think-OFF, n=20 por idioma):

| Idioma | pp=0.0 (Any / w/1k) | pp=1.5 (Any / w/1k) | Impacto |
|---|---:|---:|---|
| Aleman | 25,0 % / 1,01 | 70,0 % / 2,89 | +45 pp, 2,85x |
| Japones | 30,0 % / 0,56 | 35,0 % / 7,77 | 13,8x densidad |
| Frances | 10,0 % / 0,25 | 5,0 % / 0,12 | Plano |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Adaptador LoRA: 0,3 GB de repositorio; requiere cargar el modelo base Qwen4-35B-A3B completo, por lo que la VRAM depende de la cuantizacion del base.
- GGUFs GSQ-RCO (Q2_K_XL, IQ3_XXS, IQ3_S): 16-24 GB de VRAM, aptos para RTX 4090 (24 GB), RTX 4080 Super (16 GB) en las variantes mas agresivas y A100 40 GB.
- GGUFs estandar (UD-Q4_K_XL, UD-Q6_K, Q8_0): 24-48 GB de VRAM, recomendados para A100 80 GB, H100, L40S o configuraciones multi-GPU en consumer.
- Despliegue: llama.cpp y Ollama para los GGUFs; vLLM, TGI y PEFT para el adaptador en safetensors sobre el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada. La cabeza MTP integrada en los GGUFs permite decodificacion especulativa, lo que reduce la latencia por token en generacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ungarbled-LoRA | 46,35 M (adaptador) sobre 56,8 B base | No disponible | Correccion de fugas multilingues | Apache-2.0 | HF, GGUF |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B (MoE) | No disponible | Modelo generalista multimodal | Apache-2.0 | HF |
| Adaptadores LoRA multilingues genericos | Variable | Depende del base | Ajuste de estilo o idioma | Variable | HF |

No se dispone de datos de benchmarks comparativos frente a otros adaptadores de correccion linguistica en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere cargar Qwen/Qwen4-35B-A3B, con el coste de VRAM y computo asociado al modelo base.
- presence_penalty=1.5, el valor recomendado por Qwen4, multiplica por 2,85 la densidad de fugas en aleman y por 13,8 en japones; debe usarse presence_penalty=0.0 en produccion con prosa europea y japonesa.
- Persisten fugas residuales: 25 % de Any-Leak en aleman Stress20, 30 % en japones y 28 % en neerlandes zero-shot; la mayoria son terminos benignos (ca., vs., B-tree, CS) segun la auditoria de texto crudo, pero no son cero.
- El neerlandes muestra la mayor densidad de fugas (3,21 palabras por 1000) pese a la correccion, al ser un idioma no visto en entrenamiento.
- Riesgo de alucinacion inherente al modelo base, no corregido ni evaluado por el adaptador.
- Sesgos del modelo base (entrenamiento predominantemente en ingles y chino) no se eliminan, solo se mitiga su manifestacion como fugas de tokens.
- Licencia Apache-2.0 permite uso comercial, pero el adaptador hereda las limitaciones y terminos del modelo base; verificar la licencia de Qwen4-35B-A3B en el repositorio original.
- Las evaluaciones son de tamano reducido (n=12 a n=35 por suite) y generadas por el propio autor; no hay validacion independiente en la informacion disponible.
- No se especifican longitud de contexto ni numero de parametros activos del MoE en la model card.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-LoRA
- GGUFs de bajo consumo (GSQ-RCO): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GSQ-RCO-GGUF
- GGUFs estandar: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Investigacion del autor: https://coldservelabs.com/research
- Sitio del laboratorio: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
