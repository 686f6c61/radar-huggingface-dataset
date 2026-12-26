# LeonidasTGBU/Temple-Tiny-LFM25-1.2B-Complete

## Resumen
Temple-Tiny-LFM25-1.2B-Complete es un paquete de publicacion autocontenido del modelo base LFM2-1.2B, distribuido por el usuario LeonidasTGBU bajo la etiqueta "temple-models" y asociado al proyecto runa-os. No es un modelo entrenado desde cero: se trata de un bundle que reune los pesos del modelo base (arquitectura Lfm2ForCausalLM, 1.170.340.608 parametros) junto con parches de motor para vLLM, kernels de serving, manifiestos de integridad y "sidecars" de memoria denominados engrams.

El modelo base es un transformer hibrido de 16 capas, de las cuales solo 6 son capas de atencion (con 32 cabezas de consulta y 8 de clave-valor, head_dim 64, RoPE theta 1.000.000 y 65.536 tokens de vocabulario). Su metadato de posiciones maximas es 204.800, y el bundle incluye verificaciones de recuperacion en contexto del tipo "aguja en un pajar" a 200.000 tokens con 4/4 aciertos.

Es relevante para desarrolladores que quieran evaluar tecnicas de compresion de KV cache (MLA con compresion declarada de 30,12x), cuantizacion ternaria de 5 trits ("H-Tern") y memoria aumentada por sidecars, todo empaquetado para desplegarse con transformers o vLLM. Al ser un repositorio de autor individual, sin descargas ni "likes" y sin licencia ni idiomas declarados, debe tratarse como material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (lfm2, transformer con mezcla de capas de atencion y capas sin atencion: 6 capas de atencion de 16) |
| Parametros totales | 1.170.340.608 (1,17 B) |
| Parametros activos | no disponible (is_moe = false) |
| Longitud de contexto | 204.800 posiciones maximas; 200.000 tokens verificados en su prueba NIAH; 16.384 configurados en el ejemplo de vLLM |
| Tipos de cuantizacion | BF16 (pesos publicados en safetensors) y artefactos "H-Tern" de 5 trits incluidos en el bundle |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (1 shard, 2,18 GiB); tamano total del repo 2,8 GB |

Detalles adicionales de arquitectura declarados en el bundle: hidden_size 2048, num_attention_heads 32, num_key_value_heads 8, head_dim 64, rope_theta 1.000.000, vocab_size 65.536, weight_bytes 2.340.697.936.

## Arquitectura y entrenamiento
El modelo sigue la arquitectura lfm2, un diseno de capas mixtas: de las 16 capas ocultas, solo 6 son de atencion y el resto emplea mecanismos sin estado de atencion por token, lo que reduce el coste de inferencia frente a un transformer denso equivalente. La pila de atencion usa 8 cabezas KV para 32 cabezas de consulta (ratio 4:1) con dimension de cabeza 64 y RoPE con theta 1.000.000, lo que permite extrapolar hasta 204.800 posiciones. El bundle incorpora, ademas, ajustes de decodificacion agrupada y latente etiquetados como "MLA" (multi-head latent attention) con dimension latente d_c 128 y dimension RoPE d_r 32, que reconocen una memoria KV de 12.288 bytes por token en BF16 y 408 bytes por token en el perfil "k4v2_g128".

No hay informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset, ni sobre fases de RLHF, DPO o SFT del modelo base. Las innovaciones destacadas del bundle son de infraestructura, no de entrenamiento: un plugin de vLLM (temple_vllm_plugin), kernels de serving, una memoria externa "engram" en dos variantes (quad con base_nll 6,307729 frente a true_engram_nll 5,678432, y v2 "cuckoo cartridge" con nll_gain de 5,284429) y un kernel empaquetado de cuantizacion de 5 trits. El manifest SHA256SUMS.txt permite verificar la integridad de cada fichero.

## Capacidades
- Generacion de texto autorregresiva con `AutoModelForCausalLM` y `AutoTokenizer` (requiere `trust_remote_code=True`).
- Conversacion: el modelo esta etiquetado como "conversational" y "endpoints_compatible".
- Recuperacion en contexto largo: la prueba NIAH del bundle obtiene 4/4 aciertos a 200.000 tokens en profundidades 0,1/0,4/0,7/0,95 (posiciones 20.000, 80.000, 140.000 y 190.000).
- Existe una prueba adicional etiquetada "check2b_dense_256_uuid_niah", aunque los datos citados estan truncados y no se muestran resultados.
- Memoria aumentada: los sidecars "engram quad" y "engram v2 cuckoo cartridge" actuan como memoria externa enchufable (`--prompt` + `run_with_engrams.py`).
- Inferencia con vLLM mediante el plugin incluido en `engine_patches/temple_vllm_plugin`.
- Capacidad de cuantizacion ternaria empaquetada (5 trits) mediante `packed_5trit_kernel.py`.
- Razonamiento, codigo, matematicas, tool calling, agentes, vision, audio y capacidades multilingues: no disponible (no documentadas).

## Casos de uso
- Evaluacion de compresion de KV cache: el bundle reporta 30,12x de compresion frente a BF16, con 2,289 GiB de contexto BF16 reducidos a 0,076 GiB en el perfil MLA sub4; es adecuado para reproducir esas mediciones antes de decidir tecnicas de memoria en produccion.
- Pruebas de recuperacion en contexto largo: las pruebas NIAH a 200.000 tokens permiten validar pipelines de documentos extensos (contratos, expedientes) sin asumir el coste de un modelo de mayor tamano.
- Banco de pruebas de cuantizacion ternaria: los artefactos H-Tern y el kernel de 5 trits permiten medir el impacto en perplejidad de pesos de baja precision sobre un modelo de 1,17 B.
- Servicio local con vLLM: el ejemplo incluido arranca el modelo con `--dtype bfloat16 --trust-remote-code --max-model-len 16384 --gpu-memory-utilization 0.85`, util para validar el plugin y el rendimiento de la roofline P4.
- Prototipos de memoria externa para asistentes: el cartucho de cangrejo v2 reporta una ganancia de NLL de 5,284 (de 5,816 a 0,532) sobre datos propios, util para experimentar con recuperacion de hechos y memoria persistente en agentes conversacionales.
- Trazabilidad y auditoria de vehiculos de despliegue: el manifest SHA-256 y el fichero de "receipt" de serving permiten integrar verificacion de integridad en un pipeline de CI antes de servir el modelo.
- Experimentacion de investigacion sobre arquitecturas lfm2: el desglose de capas (6 de atencion frente a 10 sin atencion) sirve para comparar coste y calidad frente a transformers densos de tamano parecido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos numeros publicados son metricas internas del bundle:

| Metrica | Valor |
|---|---|
| base_nll (engram quad) | 6,307729 |
| true_engram_nll (engram quad) | 5,678432 |
| shuffled_hash_nll (engram quad) | 6,212472 |
| base_nll (engram v2) | 5,816535 |
| plugged_nll (engram v2) | 0,532106 |
| nll_gain (engram v2) | 5,284429 |
| NIAH a 200.000 tokens | 4/4 (recall 1,0) |
| Compresion KV MLA sub4 frente a BF16 | 30,12x |
| Error maximo absoluto de absorcion MLA | 6e-08 |
| Error maximo RoPE en fp64 | 1,192e-07 |

## Requisitos de hardware
- VRAM estimada en BF16: alrededor de 2,18 GiB de pesos (2.340.697.936 bytes) mas KV cache. Con 200.000 tokens en BF16 el KV declarado ocupa 2,289 GiB; en el perfil MLA sub4 baja a 0,076 GiB.
- En una GPU consumer cabe con holgura: en BF16, por debajo de los 16 GB de una RTX 4090/4080 o de una RTX 3090, sumando KV segun el perfil elegido; el ejemplo de vLLM reserva 0,85 de la memoria de GPU.
- GPU recomendadas: el "receipt" del bundle se genero en `cuda:0`; no se indican modelos concretos de GPU (A100, H100, RTX 4090) en la informacion disponible.
- Despliegue: transformers (`AutoModelForCausalLM` con `device_map="auto"`), vLLM con el plugin incluido, y el script `run_with_engrams.py`. Son compatibles con llama.cpp, Ollama o TGI: no disponible (no se documentan).
- Latencia y throughput: no disponible. El bundle cita una "P4 roofline receipt" con flag `eval.fleet_200k_mla_3x_gate_v1` pero sin cifras de tokens por segundo en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Temple-Tiny-LFM25-1.2B-Complete | 1,17 B | 204.800 (16.384 en el ejemplo vLLM) | no disponible | Hugging Face, 0 descargas | Bundle con parches vLLM, engrams y H-Tern |
| Modelos Llama de 1B-2B (familia) | no disponible | no disponible | no disponible | no disponible | Solo referencia generica de categoria |
| Modelos lfm2 base de 1,2 B | no disponible | no disponible | no disponible | no disponible | Este bundle declara usar el base lfm2 |

No se dispone de datos de rendimiento de terceros ni de los modelos base en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa fiable.

## Limitaciones y advertencias
- Repositorio sin descargas ni "likes", creado y actualizado el 2026-12-25: no hay evidencia de uso, revisiones comunitarias ni mantenimiento.
- Licencia no disponible: no es posible confirmar los terminos de uso comercial ni de redistribucion; debe tratarse como uso experimental hasta verificar el origen de los pesos base y sus condiciones.
- Idiomas no disponibles: no hay garantias de calidad multilingue; el tokenizer y la evaluacion estan orientados, presumiblemente, a un uso muy concreto de la autoria.
- Riesgo de alucinacion no evaluado en la documentacion; las pruebas publicadas (NIAH, NLL) miden recuperacion y perplejidad, no veracidad.
- El ejemplo de vLLM limita `--max-model-len 16384` aunque la ventana nominal sea 204.800: el funcionamiento a 200.000 tokens esta demostrado en un entorno de pruebas especifico y con perfil MLA propio, no en servir estandar.
- Requiere `trust_remote_code=True` para transformers y la instalacion del plugin de vLLM; eso implica ejecutar codigo de terceros en el entorno de produccion.
- El fichero de "receipt" esta truncado en la model card (la seccion `check2b_dense_256_uuid_niah` no se muestra completa), por lo que no todos los resultados declarados son verificables desde la informacion disponible.
- Las metricas de engram son autoinformadas y sin comparacion externa; la ganancia de NLL de 5,284 debe considerarse una propiedad del protocolo de evaluacion del autor, no una cifra homologada.
- Terminos "H-Tern" y "5 trits" no cuentan con documentacion de precision ni de perdida de calidad mas alla de lo incluido en el bundle.

## Enlaces
- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-LFM25-1.2B-Complete
- Fichero de integridad (dentro del repo): SHA256SUMS.txt
- Script de inferencia con engrams (dentro del repo): run_with_engrams.py
- Plugin de vLLM (dentro del repo): engine_patches/temple_vllm_plugin
- Kernels de serving (dentro del repo): engine_patches/serving_kernels
- Papers, blogs, repositorios y demos externos: no disponible en la informacion proporcionada.
