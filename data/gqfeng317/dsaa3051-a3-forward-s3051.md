# gqfeng317/dsaa3051-a3-forward-s3051

## Resumen

dsaa3051-a3-forward-s3051 es un adaptador LoRA de rango 8 desarrollado por el usuario gqfeng317 sobre el modelo base meta-llama/Llama-2-7b-chat-hf. Se trata de un artefacto academico creado para la asignatura DSAA 3051, entrenado con solo 62 pares de instruccion-respuesta seleccionados por el propio modelo chat a partir de los 150 candidatos del dataset LIMA. No es un modelo de proposito general ni un lanzamiento de producto: es un experimento de ajuste fino de bajo coste.

La relevancia tecnica es limitada pero ilustrativa. El adaptador se aplica unicamente sobre las proyecciones query y value de la atencion, manteniendo el backbone congelado en cuantizacion NF4 durante el entrenamiento. Esto lo convierte en un ejemplo de PEFT (parameter-efficient fine-tuning) extremo: con un conjunto de datos minusculo y un rank bajo, se persigue modificar el estilo de respuesta del modelo sin reentrenar los 7.000 millones de parametros del transformer original.

El modelo hereda la arquitectura y el contexto de Llama 2 7B Chat (transformer decoder-only, 4.096 tokens de contexto) y se distribuye como pesos PEFT en safetensors, no como checkpoint completo. Cualquier uso requiere descargar el modelo base por separado y cargar el adaptador con la libreria PEFT. La licencia es la Llama 2 Community License, con las restricciones que esta impone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) con adaptador LoRA de rango 8 sobre proyecciones query y value |
| Parametros totales | 7.000 millones (modelo base); el adaptador LoRA anade un numero reducido de parametros entrenables (no disponible el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (heredada de Llama 2 7B Chat) |
| Tipos de cuantizacion | Entrenamiento con backbone en NF4; el adaptador se distribuye en safetensors. El modelo base admite cuantizaciones estandar (4-bit, 8-bit, GGUF) por separado |
| Idiomas soportados | no disponible (no declarados en la model card; el modelo base esta optimizado para ingles) |
| Licencia | Llama 2 Community License (llama2) |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base completo |

## Arquitectura y entrenamiento

El adaptador se monta sobre Llama 2 7B Chat, un transformer decoder-only con atencion multi-cabeza estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios. La intervencion consiste en un LoRA de rango 8 aplicado exclusivamente a las matrices de proyeccion query y value de cada capa de atencion, dejando el resto de pesos congelados. Durante el entrenamiento el backbone se mantuvo en cuantizacion NF4, lo que reduce drasticamente el consumo de memoria del proceso de ajuste.

El dataset de entrenamiento son 62 pares instruccion-respuesta seleccionados por el modelo chat original a partir de los 150 candidatos del dataset LIMA. No se documenta el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; por el volumen de datos, se trata de un ajuste supervisado muy ligero orientado a modificar el comportamiento de seguimiento de instrucciones. No se declaran innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Llama 2 7B Chat.
- Seguimiento de instrucciones (instruction following), objetivo declarado del ajuste.
- Razonamiento basico y respuesta a preguntas en ingles, con las limitaciones del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no declaradas; el modelo base esta centrado en ingles.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Experimentacion academica con PEFT: el adaptador sirve como ejemplo reproducible de ajuste LoRA de bajo rango sobre un modelo de 7.000 millones de parametros con backbone cuantizado en NF4, util para cursos y talleres.
- Investigacion sobre instruction following con datos minimos: permite estudiar como 62 pares de ejemplo modifican el comportamiento de un modelo chat ya alineado.
- Prototipado rapido de asistentes conversacionales en entornos de laboratorio, siempre que el dominio y el idioma coincidan con el ingles y el estilo del dataset LIMA.
- Evaluacion comparativa de adaptadores: util como linea base de bajo coste frente a otros LoRA entrenados sobre el mismo backbone.
- Demostraciones docentes de carga de adaptadores con PEFT y de gestion de cuantizacion NF4 en memoria reducida.
- Pruebas de integracion en pipelines de Hugging Face Transformers para validar el flujo base mas adaptador antes de escalar a ajustes mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en FP16 requiere aproximadamente 14 GB; en cuantizacion 4-bit (NF4 o GGUF Q4) baja a unos 4-5 GB. El adaptador LoRA anade un consumo marginal.
- GPU recomendadas: A100 40 GB u H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16; RTX 3090 o RTX 4080 para cuantizacion 8-bit.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superior con cuantizacion 4-bit; en FP16 requiere al menos 16 GB.
- Opciones de despliegue: Hugging Face Transformers con PEFT para cargar el adaptador; llama.cpp u Ollama solo si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI requieren fusionar previamente el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dsaa3051-a3-forward-s3051 | 7.000 M (base) + LoRA r8 | 4.096 | Adaptador PEFT sobre Llama 2 7B Chat | Llama 2 Community | Hugging Face (20 descargas) |
| meta-llama/Llama-2-7b-chat-hf | 7.000 M | 4.096 | Modelo completo | Llama 2 Community | Hugging Face (oficial) |
| Mistral-7B-Instruct-v0.2 | 7.000 M | 32.768 | Modelo completo | Apache 2.0 | Hugging Face |
| Zephyr-7b-beta | 7.000 M | 32.768 | Modelo completo (DPO) | MIT | Hugging Face |

Frente al Llama 2 7B Chat original, este adaptador solo cambia el comportamiento en instruction following con un ajuste minimo; no aporta contexto ampliado ni mejoras medibles publicadas. Mistral-7B-Instruct y Zephyr-7b-beta ofrecen contexto mucho mayor, licencias mas permisivas y, en el caso de Zephyr, un alineamiento con DPO sobre un dataset mayor.

## Limitaciones y advertencias

- Entrenado con solo 62 pares de ejemplo: el riesgo de sobreajuste y de degradacion del comportamiento general es alto.
- No se han publicado evaluaciones; no hay evidencia de mejora medible frente al modelo base.
- Riesgo de alucinacion heredado de Llama 2 7B Chat, sin mitigaciones adicionales documentadas.
- Idiomas no declarados; el modelo base esta orientado al ingles y el castellano puede degradarse.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Licencia Llama 2 Community: restricciones para uso comercial, obligacion de incluir el aviso de licencia y limite de 700 millones de usuarios mensuales para productos derivados.
- El adaptador no es un modelo autonomo: requiere descargar el modelo base y cargarlo con PEFT; no funciona con llama.cpp u Ollama sin fusion previa.
- Repositorio de 0.0 GB y solo 20 descargas: no hay comunidad ni soporte; el artefacto es puramente academico.

## Enlaces

- Hugging Face: https://huggingface.co/gqfeng317/dsaa3051-a3-forward-s3051
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Repositorio ModelScope del checkpoint original: https://www.modelscope.cn/models/shakechen/Llama-2-7b-chat
- Licencia Llama 2: https://ai.meta.com/llama/license/
- Libreria PEFT: https://github.com/huggingface/peft
