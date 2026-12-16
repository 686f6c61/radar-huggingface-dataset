# mavis-ai/Qwen3.6-35B-MoE-Q3T

## Resumen

mavis-ai/Qwen3.6-35B-MoE-Q3T es una cuantizacion data-free del modelo multimodal Qwen3.6-35B-A3B de Qwen (Alibaba Group), empaquetada por mavis-ai para su sistema R.E.V.I.S. en Apple silicon. Se trata de un derivado cuantizado, no de un fine-tune: no se aplico entrenamiento de ningun tipo sobre el checkpoint oficial. El repositorio redistribuye los pesos bajo licencia Apache 2.0 e incluye, ademas del modelo principal, dos drafters de decodificacion especulativa (MTP y DFlash) en 8 bits.

El modelo base es un MoE multimodal de 40 capas, tamano oculto 2048, 256 expertos enrutados con 8 activos mas un experto compartido, y una longitud de contexto de 262.144 tokens. Acepta texto, imagenes y video. La cuantizacion Q3T aplica codificacion trellis de 3 bits por peso a los expertos enrutados (K3) y cuantizacion afina de 6 bits con grupo 64 al resto de proyecciones lineales (N6), dejando en BF16 los routers, las puertas de seleccion, las normas y la torre de vision.

Su relevancia practica radica en que reduce el peso a 15,15 GB (14,1 GiB) sin datos de calibracion, lo que permite ejecutar un MoE de 35B en Mac con memoria unificada. La contrapartida es una compatibilidad muy restringida: los tensores trellis exigen los kernels de Q.E.L.V.A.R.I. y el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (texto, imagen, video) con atencion lineal; 40 capas, hidden size 2048 |
| Parametros totales | 35B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 8 expertos enrutados de 256 + 1 experto compartido (A3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q3T: expertos enrutados K3 (trellis 3 bits, codebook MCG, tiles 16x16, rotacion Hadamard 128 puntos); resto lineal N6 (afina 6 bits, grupo 64); routers, gates, normas y vision tower en BF16; KV cache en 8 bits en tiempo de ejecucion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (core + 8 shards de expertos) y tensores trellis (`.trellis`, `.suh`, `.svh`); drafters en safetensors 8-bit afina g64 |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer MoE multimodal de 40 capas con hidden size 2048, 256 expertos enrutados de los que se activan 8 por token, mas un experto compartido. Incorpora proyecciones de atencion lineal (`in_proj_a`, `in_proj_b`) ademas de atencion estandar, y una torre de vision que procesa imagenes y video. La seleccion de expertos es un top-k discontinuo, por lo que el router (`mlp.gate`) y `shared_expert_gate` se conservan en BF16 para no degradar la decision de enrutamiento.

Esta ficha corresponde a un derivado cuantizado, no a un modelo entrenado desde cero: no hubo entrenamiento, RLHF, DPO ni calibracion. La receta Q3T es fija y data-free: una anchura por clase de modulo elegida por regla escrita, sin conjunto de calibracion, sin redondeo por Hessiano, sin matriz de importancia y sin quantization-aware training. Los expertos se codifican minimizando el MSE de los pesos rotados con una rotacion Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`). La revision de origen del checkpoint es `995ad96eacd98c81ed38be0c5b274b04031597b0`.

El paquete incluye dos drafters para decodificacion especulativa: un drafter MTP `Draft-Q8` con su `ProposalHead` (0,91 GB + 0,22 GB) y un drafter de bloques `DFlash-Q8` (0,44 GB), atribuido a Z-Lab. Juntos suman 1,60 GB. El core (`model-core-00001-of-00001.safetensors`, 2,91 GB) agrupa densas, atencion, embeddings, routers y vision; los ocho shards de expertos (`model-experts-0000{1..8}-of-00008.safetensors`, 1,53 GB cada uno) estan separados para que el motor mapee expertos de forma independiente.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y video como entrada (pipeline `image-text-to-text`).
- Codigo y matematicas: capacidades heredadas del modelo base Qwen3.6-35B-A3B (no se detallan en la informacion disponible).
- Decodificacion especulativa integrada mediante drafters MTP y DFlash, con `ProposalHead` para el drafter MTP.
- Soporte de agentes: el modelo se distribuye para R.E.V.I.S., un sistema operativo cognitivo local para IA multiagente en Mac.
- Capacidades multilingues: no disponible (el campo de idiomas del repositorio esta vacio).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia local en Mac con IA multiagente: el modelo esta empaquetado para R.E.V.I.S. v1.3.4 o posterior, un sistema operativo cognitivo 100 % local; su peso de 14,1 GiB encaja en equipos Apple silicon con memoria unificada suficiente y evita enviar datos a la nube.
- Analisis de documentos tecnicos con imagenes: al aceptar texto e imagen y disponer de 262.144 tokens de contexto, puede procesar informes extensos con figuras, tablas escaneadas y capturas en una sola pasada.
- Revision de video: la entrada de video permite resumir o extraer informacion de grabaciones dentro del mismo modelo, sin pipeline separado de vision.
- Generacion asistida de codigo en local: un MoE con 8 expertos activos mantiene un coste de computo por token bajo frente a un denso de 35B, adecuado para autocompletado y refactorizacion en entornos sin conexion.
- Prototipado de agentes con decodificacion especulativa: los drafters MTP y DFlash incluidos permiten medir el beneficio de la decodificacion especulativa en flujos multi-paso sobre el mismo checkpoint.
- Evaluacion de cuantizacion sin calibracion: util como referencia para estudiar el impacto de K3 (trellis 3 bits) frente a Q4T (K4) y Q5T (K5) con la misma receta N6 en densas.
- Despliegue aislado en entornos con requisitos de privacidad: al ejecutarse integramente en local con pesos abiertos Apache 2.0, sirve para casos donde no se permite salida de datos.

## Benchmarks y rendimiento

La model card describe una evaluacion de distancia KLD frente al modelo en BF16: distribuciones next-token en modo teacher-forced sobre 48 documentos (17.877 posiciones puntuadas en tres estratos: WikiText-2, documentos tecnicos y respuestas del propio modelo), vocabulario completo y KV cache emulado a 8 bits. Los brazos se ejecutaron en harnesses de investigacion sobre GPU que decodifican exactamente los codigos de peso, no a traves de Q.E.L.V.A.R.I. Los valores numericos de KLD no estan disponibles en la informacion proporcionada.

| Metrica | Q3T vs BF16 | Notas |
|---|---|---|
| KLD next-token (48 documentos, 17.877 posiciones) | no disponible | Estratos: WikiText-2, tecnicos, respuestas propias; KV cache 8 bits |
| MMLU / HumanEval / GSM8K | no disponible | No publicados en la informacion disponible |

## Requisitos de hardware

- VRAM/memoria para inferencia: pesos de 15,15 GB (14,1 GiB) mas drafters de 1,60 GB; con KV cache en 8 bits, el consumo total depende de la longitud de contexto usada.
- GPU recomendadas: no disponible. El modelo esta orientado a Apple silicon (tag `apple-silicon`), no a GPU NVIDIA.
- Cabe en GPU consumer: no disponible; la model card no documenta ejecucion en GPU consumer.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o posterior con el motor Q.E.L.V.A.R.I. No funciona en mlx-lm, mlx-vlm, transformers ni vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Qwen3.6-35B-MoE-Q3T | 35B (A3B), K3+N6 | 262.144 | safetensors + trellis | Apache 2.0 | Solo R.E.V.I.S. / Q.E.L.V.A.R.I. |
| Qwen/Qwen3.6-35B-A3B | 35B (A3B), BF16 | 262.144 | safetensors | Apache 2.0 | Ecosistema estandar (transformers, vLLM) |
| Q4T / Q5T (misma familia mavis-ai) | 35B (A3B), K4+N6 / K5+N8 | 262.144 | safetensors + trellis | Apache 2.0 | Solo R.E.V.I.S. / Q.E.L.V.A.R.I. |

La comparativa de rendimiento frente a estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad muy restringida: los expertos enrutados se almacenan como tensores trellis (`.trellis`, `.suh`, `.svh`) que requieren los kernels de Q.E.L.V.A.R.I.; el modelo no se ejecuta en mlx-lm, mlx-vlm, transformers ni vLLM.
- Cuantizacion agresiva en expertos: 3 bits por peso (K3) sin calibracion, redondeo por Hessiano ni QAT; el impacto en calidad solo esta acotado por la evaluacion KLD descrita, cuyos valores no se publican en la informacion disponible.
- Riesgo de alucinacion: no documentado en la informacion proporcionada; aplican las cautelas habituales de un modelo de lenguaje en produccion.
- Idiomas: el campo de idiomas del repositorio esta vacio; no hay confirmacion de cobertura multilingue.
- Licencia: Apache 2.0 permite uso comercial, pero los derechos del modelo subyacente siguen siendo de sus autores originales; mavis-ai declara no reclamar propiedad.
- Advertencia sobre el manifiesto: `q4t_manifest.json` incluye entradas de cache local (`.cache/...`) que no forman parte del repositorio, y marca `runtime_forward_verified: false`; la conversion verifico los pesos efectivos, no una pasada forward de Q.E.L.V.A.R.I.
- Recuento de parametros no verificado: el tamano de 35B procede del nombre del modelo base; no debe inferirse VRAM a partir de ese dato.
- Drafters: su uso depende del soporte de decodificacion especulativa de R.E.V.I.S.; no hay datos de latencia o throughput publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Qwen3.6-35B-MoE-Q3T
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado en tags: arxiv:2602.06036 (no disponible el enlace directo en la informacion proporcionada)
