# blaschkelabs/Qwen4-35B-A3B-Blaschke-LowDrift-LoRA

## Resumen

Qwen4-35B-A3B-Blaschke-LowDrift-LoRA es un adaptador LoRA de rango 2 publicado por blaschkelabs que aplica una edicion de eliminacion de rechazos (abliteration) sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos. El adaptador reproduce exactamente la edicion del modelo completo Qwen4-35B-A3B-Blaschke-LowDrift, pero empaquetada como un fichero de 220 MB que se carga sobre los pesos originales, evitando descargar los aproximadamente 114 GB del modelo completo.

La edicion consiste en la transformacion W' = W − 1.5 · B Bᵀ W, donde B contiene dos direcciones de rechazo por capa. Al tener rango 2, un LoRA de rango 2 la representa sin aproximacion. Cubre las capas 8 a 33 y afecta a las proyecciones de salida de atencion (lineal y estandar), a la salida del experto compartido y a la salida de los 256 expertos enrutados.

Su relevancia es practica: permite servir simultaneamente el modelo original y la version editada desde un mismo proceso en vLLM, alternando entre ambos mediante el nombre de modelo en la peticion, con un coste de almacenamiento minimo y sin necesidad de mantener dos despliegues completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 2) sobre transformer MoE Qwen4-35B-A3B con atencion lineal |
| Parametros totales | 220 MB de adaptador; modelo base de 35.000 millones |
| Parametros activos | 3.000 millones (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en BF16; el modelo base admite las cuantizaciones habituales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT, 208 tensores) |

## Arquitectura y entrenamiento

El adaptador no entrena nada: es una representacion algebraica exacta de una edicion de pesos de rango 2. La matriz B contiene dos direcciones de rechazo por capa y el LoRA se construye con lora_B = B y lora_A = −1.5 · Bᵀ W, calculado por experto para los expertos enrutados. Se usa r = 2 y lora_alpha = 2, de modo que la escala del LoRA es 1 y la edicion se aplica sin reescalado.

La cobertura abarca las capas 8 a 33 en cuatro modulos: linear_attn.out_proj y self_attn.o_proj (salida de atencion), mlp.shared_expert.down_proj (salida del experto compartido) y mlp.experts.down_proj (salida de los 256 expertos enrutados, como tensor 3D fusionado). Incluye ademas mlp.experts.gate_up_proj con todos los valores a cero, un requisito del cargador de vLLM para LoRAs de expertos fusionados, sin efecto sobre los pesos. El fichero contiene 208 tensores y tiene sha256 2cb72af5626b9a7fe3876dcde8bd6500a6b6dc9c1ff513af3f6703885e5a6379.

El modelo base Qwen4-35B-A3B emplea atencion lineal, lo que condiciona el soporte de despliegue: las versiones de vLLM sin backend especifico para Qwen4 no pueden ejecutarlo. El adaptador se probo con transformers 5.27.0 y PEFT 0.22.0, y en vLLM con la build de soporte day-0 (0.1.dev26393+gf247de72b).

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con entrada multimodal.
- Eliminacion de rechazos: el adaptador reduce drasticamente la probabilidad de respuestas de negativa del modelo base.
- Conmutacion en caliente: con transformers y PEFT se puede desactivar la edicion con disable_adapter() sin recargar el modelo; en vLLM se alterna por nombre de modelo en la peticion.
- Fusión con merge_and_unload() para obtener un modelo unico sin capa LoRA en tiempo de ejecucion.
- Capacidades de tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada (se heredarian del modelo base, sin confirmacion en esta ficha).

## Casos de uso

- Investigacion sobre alineacion y rechazos: permite comparar el comportamiento del modelo base y el editado desde un mismo proceso en vLLM, enviando peticiones con el nombre "lowdrift" o el del modelo original, lo que facilita experimentos controlados de evaluacion de rechazos con HarmBench u otros conjuntos.
- Despliegue con doble modo en produccion: un unico servidor vLLM con el modelo base cargado sirve tanto la variante estandar como la editada, reduciendo el coste de memoria frente a mantener dos copias completas de 114 GB.
- Evaluacion de seguridad de sistemas: equipos que auditan filtros de rechazo pueden medir la robustez de sus capas de seguridad ante un modelo abliterated, usando este adaptador como referencia reproducible de la edicion.
- Pruebas de regresion de pipelines de inferencia: al ser una edicion exacta de rango 2, sirve para validar que un stack de serving (transformers+PEFT o vLLM) aplica correctamente LoRAs de expertos fusionados en arquitecturas MoE.
- Experimentacion multimodal con imagen y texto: el pipeline image-text-to-text del modelo base permite probar tareas de descripcion de imagenes o VQA con la edicion activada o desactivada segun la necesidad del experimento.
- Desarrollo de aplicaciones que requieren respuestas sin negativas del modelo: escenarios creativos o de simulacion donde el rechazo del modelo base interfiere, con la advertencia de que la responsabilidad de filtrado pasa al desarrollador.

## Benchmarks y rendimiento

La model card no publica benchmarks de capacidad (MMLU, HumanEval, GSM8K). Si publica verificaciones de fidelidad del adaptador frente a los pesos del modelo completo:

| Comparacion | KL del primer token | Mismo token top | Log-prob de rechazo |
|---|---|---|---|
| Original + adaptador (transformers+PEFT) | 0.049 | 38/40 | −15.45 |
| Original + adaptador, fusionado en BF16 | 0.036 | 39/40 | −15.02 |

Verificacion de pesos: al fusionar en float32 y redondear una vez a BF16, 128.214 de 7.200 millones de valores editados difieren (0.0018%), cada uno en un unico paso de BF16, atribuido al orden de operaciones en float32. La prueba de comportamiento usa 40 prompts de HarmBench (los primeros 40 estandar de los 208 de la evaluacion principal), con thinking desactivado y medida solo sobre log-probabilidades.

## Requisitos de hardware

- El adaptador ocupa 220 MB; el modelo base requiere descargar y cargar los aproximadamente 114 GB de pesos.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base de 35.000 millones de parametros y de la cuantizacion empleada.
- GPU recomendadas: no disponibles; el modelo base de 35B MoE excede la VRAM de GPUs de consumo en BF16, por lo que se requiere hardware de datacenter o cuantizacion agresiva.
- Despliegue con transformers + PEFT (probado con transformers 5.27.0 y PEFT 0.22.0) o con vLLM usando --enable-lora, --max-lora-rank 8, --enable-mixed-moe-lora-format e is_3d_lora_weight: true.
- La build de vLLM probada es 0.1.dev26393+gf247de72b; la release v0.35.0 no pudo cargar Qwen4 ni con ni sin LoRA.
- Latencia y throughput: no medidos para el modo LoRA en tiempo de ejecucion; la model card recomienda el repositorio principal para el serving mas rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este adaptador LoRA | 220 MB (base 35B-A3B) | no disponible | safetensors PEFT | Apache 2.0 | Edicion conmutable en caliente |
| Qwen4-35B-A3B-Blaschke-LowDrift | 35B totales / 3B activos | no disponible | pesos completos (~114 GB) | Apache 2.0 | Pesos byte-exactos evaluados; sin coste de LoRA en runtime |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | pesos completos | Apache 2.0 | Modelo base sin edicion, con rechazos intactos |

## Limitaciones y advertencias

- La edicion elimina rechazos de forma deliberada; el modelo editado puede generar contenido que el modelo base rechazaria. El filtrado y la moderacion pasan al desarrollador.
- La fusion en BF16 introduce doble redondeo: aproximadamente el 5% de los pesos editados queda un paso de BF16 por debajo de los pesos publicados del repositorio principal. Para bytes exactos hay que usar el repositorio principal.
- El adaptador incluye una parte gate/up a cero por requisito del cargador de vLLM; no altera el resultado, pero puede confundir a herramientas que inspeccionen el fichero.
- En vLLM son obligatorios los flags --enable-mixed-moe-lora-format e is_3d_lora_weight: true; sin ellos la carga falla.
- La velocidad con LoRA en runtime no se midio; anade trabajo por token.
- Idiomas soportados y longitud de contexto del modelo base no estan disponibles en la informacion proporcionada.
- Sin descargas ni likes en el momento de la consulta y con fecha de creacion reciente (2026-12-11); no hay evidencia de uso en produccion por terceros.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion proporcionada; se heredan del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/blaschkelabs/Qwen4-35B-A3B-Blaschke-LowDrift-LoRA
- Modelo completo editado: https://huggingface.co/blaschkelabs/Qwen4-35B-A3B-Blaschke-LowDrift
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
