# musatur/Kolpona-mini

## Resumen

Kolpona-mini es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario musatur y publicado en Hugging Face bajo el identificador musatur/Kolpona-mini. El modelo esta especializado en generacion y razonamiento sobre codigo de descripcion de hardware, concretamente Verilog y SystemVerilog para diseno de RTL (register-transfer level). Parte de una arquitectura transformer densa de la familia Qwen3.5, con aproximadamente 4.660 millones de parametros totales segun los pesos en safetensors.

El modelo resuelve el problema de asistir en tareas de diseno digital: generacion de modulos, testbenches y logica RTL en lenguajes de descripcion de hardware, un nicho donde los modelos generalistas rinden peor que en lenguajes de software convencionales. Al estar construido sobre una base de 4B, busca un equilibrio entre calidad y coste de despliegue, siendo viable en GPUs de consumo con cuantizacion.

Es relevante por su especializacion vertical y porque emplea el pipeline image-text-to-text heredado de la base, lo que sugiere capacidades multimodales de entrada. No obstante, el acceso es restringido (gated), la licencia es cc-by-nc-4.0 (no comercial) y el numero de descargas es muy bajo, por lo que debe evaluarse con cautela antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion; compatible con safetensors y vLLM |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-nc-4.0 (no comercial) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repositorio | 9,3 GB |
| Acceso | restringido (gated) |
| Pipeline | text-generation (etiquetado tambien como image-text-to-text) |

## Arquitectura y entrenamiento

Kolpona-mini es un fine-tune sobre Qwen/Qwen3.5-4B, un transformer denso de la familia Qwen3.5 con unos 4,66 mil millones de parametros. La etiqueta qwen3_5 y el campo base_model confirman la procedencia. El pipeline declarado como image-text-to-text sugiere que la base conserva un encoder o proyeccion multimodal, aunque la especializacion declarada del fine-tune es textual: generacion de codigo Verilog y SystemVerilog.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del ajuste (decodificacion especulativa, atencion lineal, etc.). El repositorio incluye una referencia a un paper (arxiv:2611.33973) que no se ha podido verificar en la informacion proporcionada, por lo que los detalles de metodologia deben considerarse no disponibles.

## Capacidades

- Generacion de codigo Verilog y SystemVerilog para diseno RTL.
- Razonamiento sobre logica digital, modulos, testbenches y sintesis.
- Generacion de texto general y conversacion (etiquetas conversational, text-generation).
- Posible entrada multimodal texto-imagen segun el pipeline image-text-to-text heredado de la base (no confirmado en detalle).
- Compatibilidad con vLLM para despliegue de alto rendimiento.
- Soporte de endpoints compatibles (endpoints_compatible).
- Capacidades multilingues limitadas al ingles (idioma declarado: en).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Modo thinking explicito: no disponible en la informacion.

## Casos de uso

- Generacion de modulos RTL: el modelo puede producir modulos Verilog/SystemVerilog a partir de una descripcion funcional, adecuado por su especializacion en lenguajes de descripcion de hardware.
- Creacion de testbenches: generar bancos de pruebas y estimulos para validar disenos digitales, reduciendo el trabajo manual de verificacion.
- Asistencia en diseno de hardware: ayudar a ingenieros a traducir especificaciones a logica sintetizable, aprovechando el ajuste especifico en RTL.
- Refactorizacion y explicacion de codigo HDL existente: interpretar y documentar modulos heredados, util en mantenimiento de bloques IP.
- Prototipado rapido en FPGA: generar variantes de diseno para iterar rapidamente en flujos de prototipado sobre FPGA.
- Integracion en pipelines de desarrollo con vLLM: desplegar el modelo como servicio de generacion de codigo HDL dentro de herramientas internas de diseno, gracias a la compatibilidad con vLLM y endpoints.
- Educacion y formacion: servir como asistente para explicar conceptos de Verilog y SystemVerilog a estudiantes, con la salvedad de que solo opera en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (FP16/BF16) unos 9,3 GB de pesos, por lo que se requieren aproximadamente 10-12 GB de VRAM considerando cache de activaciones; con cuantizacion de 8 bits unos 5 GB y en 4 bits unos 3 GB (estimaciones teoricas segun el tamano de parametros, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con vLLM; RTX 4090 o RTX 3090 para uso individual en precision reducida.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) usando cuantizacion; en FP16 se recomienda 16 GB o mas.
- Opciones de despliegue: vLLM (declarado en las etiquetas), transformers; llama.cpp u Ollama no confirmados en la informacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kolpona-mini | ~4,66 B | no disponible | Verilog/SystemVerilog RTL | cc-by-nc-4.0 | gated |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Generalista / multimodal | segun Qwen (no confirmada) | publica |
| Modelos de codigo generalistas de ~7B | ~7 B | variable | Codigo de software | variable | publica |

La comparacion cuantitativa de rendimiento no esta disponible. Frente a la base Qwen3.5-4B, Kolpona-mini anade especializacion en HDL pero restringe la licencia a uso no comercial y exige acceso aprobado.

## Limitaciones y advertencias

- Licencia cc-by-nc-4.0: prohibido el uso comercial sin autorizacion expresa del autor.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Solo idioma ingles declarado; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion en codigo HDL: el modelo puede generar logica sintacticamente valida pero funcionalmente incorrecta; requiere verificacion y simulacion.
- Numero de descargas muy bajo (3) y sin likes, lo que indica escasa validacion por la comunidad.
- Longitud de contexto no documentada, lo que limita la planificacion de casos con entradas largas.
- Detalles de entrenamiento y metodologia no disponibles; el paper referenciado no ha podido verificarse.
- Capacidades multimodales y de tool calling no confirmadas pese a las etiquetas del repositorio.
- Aviso de sesgos: no disponible en la informacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/musatur/Kolpona-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper referenciado (no verificado): arxiv:2611.33973
