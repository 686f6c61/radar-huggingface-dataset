# Anbukumaran1/tnea-counselling-qwen2.5-3b

## Resumen

`Anbukumaran1/tnea-counselling-qwen2.5-3b` es un ajuste fino del modelo `Qwen/Qwen2.5-3B-Instruct` orientado a la estimacion de rangos y a la seleccion de facultades en el proceso de admision de ingenieria de Tamil Nadu (TNEA). Lo firma el usuario de Hugging Face Anbukumaran1 y se distribuye como un `Qwen2ForCausalLM` de 3.000 millones de parametros con pesos fusionados (LoRA mergeada) en dos shards de safetensors.

El modelo resuelve una tarea muy acotada: dada una nota de corte (cutoff), la comunidad del candidato y la rama de preferencia, generar orientacion conversacional sobre posibles facultades y estrategias de eleccion. Se apoya en registros historicos de cortes publicados por el Directorate of Technical Education (DoTE) de Tamil Nadu entre 2021 y 2025, transformados en instrucciones estructuradas.

Es relevante como ejemplo de ajuste fino vertical de bajo coste sobre un modelo pequeno e instructivo, pero se trata de un borrador: la propia model card contiene marcadores `TODO_MEASURE` en datos de entrenamiento, configuracion y evaluacion, y el autor deja abierta la duda de si los pesos son identicos a los de `Anbukumaran1/tnea-advisor` o un checkpoint anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only denso) |
| Parametros totales | 3B (heredados del base; recuento sin verificar) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | qwen-research (Qwen Research License Agreement) |
| Formato de pesos | safetensors (2 shards) |

Datos adicionales de configuracion extraidos de la model card: `hidden_size` 2048, `num_hidden_layers` 36, `vocab_size` 151936. Tamano del repositorio: 6,2 GB.

## Arquitectura y entrenamiento

El modelo es un `Qwen2ForCausalLM` denso derivado de `Qwen/Qwen2.5-3B-Instruct`, con 36 capas y dimension oculta de 2048. Los pesos publicados son el resultado de una fusion (merge) de adaptadores LoRA tras el ajuste. La model card no documenta innovaciones propias: no hay atencion lineal, decodificacion especulativa ni modulos adicionales; la arquitectura es la estandar del base.

En entrenamiento, la fuente de datos declarada son los registros historicos de cortes de DoTE Tamil Nadu (2021–2025), convertidos a instrucciones estructuradas. Sin embargo, el tamano del dataset (`TODO_MEASURE`, con una referencia no confirmada a mas de 100.000 puntos del repositorio hermano), la particion y los hiperparametros no estan documentados en este repositorio; la model card apunta como posibles los del modelo hermano: LoRA con `r=16`, `alpha=32`, `lr=2e-4`, 3 epocas y optimizador `adamw_torch`. No se mencionan RLHF, DPO ni datos de preferencia.

## Capacidades

- Generacion de texto conversacional e instruccional en ingles, en el formato de chat de Qwen2.5.
- Estimacion orientativa de rango y de facultades a partir de cutoff, comunidad y rama.
- Formato de entrada estructurado por pares clave-valor (por ejemplo, `Cutoff: 198.50/200, Community: OC, Preferred Branch: CSE`).
- Generacion de explicaciones con hasta 512 tokens nuevos en el ejemplo de la model card.
- Capacidad multilingue: solo ingles declarado; consultas en tamil o tanglish sin probar, pese a que el dominio es Tamil Nadu.
- Tool calling / function calling: heredado potencialmente del base, no verificado ni documentado para este ajuste.
- Capacidades de agente y razonamiento multietapa: no documentadas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Orientacion a aspirantes durante el periodo de eleccion de opciones: el modelo recibe la nota de corte y la comunidad del candidato y devuelve una lista comentada de facultades plausibles, usando los cortes historicos como referencia generativa.
- Comparador de ramas para un mismo cutoff: permite pedir variaciones sobre rama de preferencia (CSE, ECE, Mecanica) para ver como cambia la horquilla de facultades sugeridas.
- Prototipos de chat de asesoramiento en pruebas A/B: ventana corta de contexto y ejecucion local en una unica GPU consumidora permiten iterar rapidamente sobre prompts en el formato chat de Qwen2.5.
- Generacion de guiones de FAQ para plataformas educativas: se emplea para redactar borradores de respuestas frecuentes sobre el funcionamiento del proceso TNEA antes de revision humana.
- Experimentos academicos de ajuste fino vertical: sirve como referencia reproducible de un LoRA fusionado sobre Qwen2.5-3B para dominios de datos tabulares convertidos en instrucciones.
- Evaluacion de riesgos de alucinacion en dominios de datos numericos: util para medir con que frecuencia un modelo de 3B inventa cortes o centros cuando no tiene el dato en el prompt.
- Servir de backend en el paquete Ollama `ollama.com/anbukumaran/tnea-advisor`, segun indica la model card, aunque la equivalencia de pesos no esta confirmada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion de evaluacion del repositorio contiene unicamente marcadores `TODO_MEASURE` para metodo, tamano de muestra, linea base y resultados por categoria.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentacion. A partir del tamano del repositorio (6,2 GB en dos shards de safetensors) y de los 3B parametros del base, caben estimaciones razonables de unos 6–7 GB en BF16/FP16 y unos 2–4 GB en cuantizaciones de 4–8 bits, aunque no estan verificadas.
- GPU recomendadas: no disponibles. Por tamano, encaja en una unica GPU consumidora de gama alta o media con al menos 8–16 GB de VRAM.
- GPU consumidoras: previsiblemente si en RTX 3090, RTX 4090 y tarjetas con 12–24 GB en FP16; en cuantizacion de 4 bits, factible en GPUs de 8 GB, sin confirmacion del autor.
- Opciones de despliegue: la model card solo documenta el uso con `transformers` (`AutoModelForCausalLM.from_pretrained`, `torch_dtype=torch.float16`, `device_map="auto"`). Los tags incluyen `text-generation-inference` y `endpoints_compatible`, que indican compatibilidad declarada con TGI y endpoints de Hugging Face Inference. Existe un paquete Ollama hermano (`ollama.com/anbukumaran/tnea-advisor`) no verificado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Incorporacion a produccion |
|---|---|---|---|---|---|
| Anbukumaran1/tnea-counselling-qwen2.5-3b | 3B | no disponible | en | qwen-research | Borrador con `TODO_MEASURE`, 5 descargas, checkpoint hermano en revision |
| Qwen/Qwen2.5-3B-Instruct (base) | 3B | no disponible en esta ficha | multilingue | qwen-research | Modelo oficial, ampliamente documentado |
| Anbukumaran1/tnea-advisor | no disponible | no disponible | no disponible | no disponible | Version principal documentada segun la propia model card del modelo aqui descrito |

## Limitaciones y advertencias

- Borrador no finalizado: la model card conserva marcadores `TODO_MEASURE` en datos de entrenamiento (tamano, particion), configuracion, evaluacion, resultados por categoria y ejemplos de fallo, y contiene una nota interna del autor (`needs_anbu`) sobre la relacion de identidad con `Anbukumaran1/tnea-advisor`.
- Riesgo alto de alucinacion en un dominio numerico: los cortes, rangos y centros sugeridos son estimaciones generativas sobre datos historicos, no consultas a una base de datos, y no hay metrica publicada que cuantifique el error.
- No es un sistema oficial de DoTE ni de TNEA; se desaconseja su uso en decisiones reales de admision o como garantia de rango o plaza.
- Sesgos: derivados del base Qwen2.5-3B-Instruct y de los registros historicos de DoTE. Los registros cubren solo Tamil Nadu y 2021–2025, por lo que no sirven para otros estados ni para cursos posteriores.
- Idioma: solo ingles declarado; consultas en tamil o tanglish no han sido probadas, lo que excluye parte de la poblacion objetivo del dominio.
- Licencia: Qwen Research License (`qwen-research`), que restringe el uso comercial; hay que revisar los terminos antes de cualquier despliegue empresarial.
- Despliegue: 5 descargas y 1 like; ausencia de evaluacion publica y de versionado revertido por el autor. En produccion, conviene fijar un checkpoint concreto y monitorizar la tasa de cortes inventados.
- Valores de hardware y contexto: no disponibles. Cualquier cifra de contexto procedente de la familia Qwen2.5 es una extrapolacion no confirmada para este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Anbukumaran1/tnea-counselling-qwen2.5-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Paquete Ollama mencionado en la model card: https://ollama.com/anbukumaran/tnea-advisor
- Repositorio hermano citado: https://huggingface.co/Anbukumaran1/tnea-advisor
