# amesianx/GLM-5.3-Flash-tr3-4bpw

## Resumen

GLM-5.3-Flash-tr3-4bpw es una cuantizacion de 4 bits (esquema uniforme K4 EXL3/TR3) de los expertos enrutados del modelo multimodal GLM-5.3-Flash-BF16, publicado por el usuario amesianx en Hugging Face. No es un modelo entrenado desde cero, sino un checkpoint derivado del modelo base de zai-org, con 87.811.157.118 parametros en los pesos completos segun los metadatos del Hub y un tamano de repositorio de 175,7 GB.

El objetivo del checkpoint es ejecutar GLM-5.3-Flash en hardware SM120 (GPUs Blackwell de consumo y workstation) con un runtime vLLM/B12X modificado que soporta tres perfiles TP2/EP2/DCP2: multimodal DFlash2, solo texto DFlash2 y solo texto con la cabeza MTP3 integrada. La propuesta tecnica combina decodificacion especulativa (MTP3 o DFlash2), KV cache MLA calibrada en NVFP4, CUDA graphs y un codec de cuantizacion reproducible (R10 Codec / EXL3) con manifiesto SHA-256.

Su relevancia reside en la fidelidad declarada frente al modelo BF16 de referencia: una divergencia KL media por token de 0,02455 nats sobre un panel sellado de 25 ventanas y 51.175 posiciones evaluadas, junto con la disponibilidad de codigo de codificacion verificable. La licencia es la ShapleyMCG License 1.0, que debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM5_NEXT (transformer con atencion MLA y capas hibridas Mamba/DFlash) con expertos enrutados cuantizados EXL3/TR3 K4 |
| Parametros totales | 87.811.157.118 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 98.304 tokens por peticion en el perfil publicado; 1.376.256 tokens de KV residentes en el perfil solo texto MTP3 |
| Tipos de cuantizacion | 4 bits uniforme K4 en expertos enrutados (EXL3/TR3); cabeza en 16 bits; KV cache MLA en NVFP4 calibrado |
| Idiomas soportados | no disponible |
| Licencia | shapleymcg-license-1.0 (license:other) |
| Formato de pesos | safetensors (libreria transformers; requiere runtime EXL3/B12X) |

## Arquitectura y entrenamiento

El checkpoint no se ha entrenado: es una cuantizacion post-entrenamiento del modelo base zai-org/GLM-5.3-Flash-BF16 (revision a6c167b62691b2bac901344b65cb651a70f53e43). El modelo base pertenece a la familia GLM5_NEXT y es multimodal de tipo image-text-to-text, con torre de vision que puede desactivarse para servir solo texto. El autor describe el checkpoint como "uniform-K4 EXL3/TR3 routed-expert", es decir, los expertos enrutados se cuantizan a 4 bits por defecto con el codec Trellis R10 (`R10TrellisCodec`), mientras que la cabeza se mantiene en 16 bits.

La innovacion principal esta en la cadena de cuantizacion y en la pila de ejecucion. El repositorio incluye un bundle de reproducibilidad (`reproducibility/r10/`) con manifiesto SHA-256 por archivo y un verificador offline (`verify_bundle.py`), byte-identico a una revision previa inmutable (`7c73450f05a151439d0f184f216b1eefcc394a31`). Para la inferencia se emplea un build personalizado de vLLM/B12X (imagen `verdictai/glm53-flash-exl3-k4:r19-sm120-tp2-ep2-dcp2-v84-dflash2`) que no es compatible con vLLM upstream. Este runtime usa grafo CUDA y KV MLA en NVFP4 calibrado, y ofrece dos estrategias de decodificacion especulativa: la cabeza MTP3 integrada en el modelo o el checkpoint externo DFlash2-7 (`incoai/GLM-5.3-Flash-DFlash2`), distribucion separada bajo CC-BY-NC-ND-4.0.

Los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada. El autor tampoco detalla el calibrado del KV NVFP4 ni el numero de muestras usadas para la cuantizacion K4.

## Capacidades

- Generacion de texto conversacional en el pipeline image-text-to-text.
- Procesamiento multimodal: entrada de imagen y texto cuando se activa la torre de vision (perfil DFlash2).
- Servicio solo texto: el perfil `language-only` desactiva la torre de vision y usa la cabeza MTP3 integrada.
- Decodificacion especulativa: dos opciones, MTP3 integrada (mas capacidad de KV) y DFlash2 externo (mejor la latencia C1 medida).
- Atencion con MLA (Multi-head Latent Attention) y KV cache en NVFP4 calibrado.
- Ejecucion paralela TP2/EP2/DCP2 sobre dos GPUs SM120 con CUDA graphs.
- Etiquetas de razonamiento (think): la model card no las menciona; no hay evidencia de modo thinking explicito.
- Tool calling y uso de agentes: no documentado en la informacion proporcionada.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Servicio de chat multimodal en local: con el perfil DFlash2 se habilitan imagenes y texto en dos GPUs SM120 con 129.473 tokens de KV residentes, adecuado para prototipos de vision-lenguaje fuera de la nube.
- Inferencia de larga duracion con el perfil solo texto MTP3: 1.376.256 tokens de KV residentes permiten atender peticiones de hasta 98.304 tokens sin descargar pesos adicionales, util para analisis de documentos extensos.
- Evaluacion de fidelidad de cuantizacion: el repositorio sirve como caso de estudio reproducible del codec R10, con verificador SHA-256 y registro de mediciones externo, para investigacion de metodos de cuantizacion por debajo de 4,5 bits por peso.
- Pipeline de investigacion sobre decodificacion especulativa: los perfiles DFlash2 y MTP3 permiten comparar latencia C1 frente a capacidad de KV en el mismo hardware, mediante los scripts `compose.sm120-tp2.yaml` y `compose.sm120-tp2-language-only.yaml`.
- Despliegue en estaciones de trabajo SM120: la imagen OCI `verdictai/glm53-flash-exl3-k4` con digest pinneado evita dependencias de vLLM upstream y permite levantar el endpoint `/v1/models` en el puerto 8012.
- Integracion en aplicaciones que ya usen la API compatible de OpenAI: el modelo declara `endpoints_compatible`, por lo que puede sustituir a modelos remotos en entornos con dos GPUs SM120 colocalizadas.

## Benchmarks y rendimiento

| Metrica | Dataset | Valor | Direccion | Notas |
|---|---|---|---|---|
| KL media por token (referencia \|\| candidato) | sealed 25-window panel, 51.175 posiciones evaluadas (revision 95f4fdd94bf29989db2e0d1054e4931f55edb6aa) | 0,024554564249958208 nats | Menor es mejor | Estimador full_vocabulary_fp64; no verificado por terceros |
| KV residentes (perfil DFlash2 multimodal) | — | 129.473 tokens | — | Perfil `compose.sm120-tp2.yaml` |
| KV residentes (perfil DFlash2 solo texto) | — | 184.619 tokens | — | Perfil `compose.sm120-tp2-language-only-dflash2.yaml` |
| KV residentes (perfil MTP3 solo texto) | — | 1.376.256 tokens | — | Perfil por defecto `compose.sm120-tp2-language-only.yaml` |
| Limite por peticion | — | 98.304 tokens | — | Techo publicado del perfil |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tarea en la informacion disponible. Las cifras de C2/C4 del benchmark bruto del autor estan limitadas por capacidad, ya que el layout de rollback hibrido Mamba/DFlash solo deja sitio a una peticion completa residente y las demas se encolan.

## Requisitos de hardware

- VRAM: el modelo requiere dos GPUs SM120 por diseno (TP2/EP2/DCP2). No se publica un desglose exacto de VRAM por GPU; el repositorio ocupa 175,7 GB en disco y la imagen OCI no incluye los checkpoints.
- GPU recomendadas: exclusivamente GPUs SM120 (arquitectura Blackwell, por ejemplo RTX PRO 6000 Blackwell o RTX 50xx) en pareja, segun los perfiles publicados. No hay soporte declarado para A100, H100 ni Ada.
- GPU de consumo: si, siempre que sean SM120; no cabe en una unica GPU de consumo con los perfiles publicados.
- Opciones de despliegue: vLLM/B12X custom (imagen `verdictai/glm53-flash-exl3-k4:r19-sm120-tp2-ep2-dcp2-v84-dflash2`), Docker Compose y script `serve-glm53-sm120-tp2.sh`. No hay soporte de llama.cpp, Ollama, TGI ni vLLM upstream. La libreria declarada es transformers, pero la ejecucion de los pesos EXL3 requiere el build EXL3/B12X.
- Extension nativa: `exllamav3_ext` debe compilarse para el ABI de PyTorch, CUDA y SM objetivo; el bundle R10 solo aporta el codigo Python/numerico.
- Latencia y throughput: no disponibles. El autor indica que DFlash2 mejora moderadamente la decodificacion C1 respecto a MTP3, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-tr3-4bpw (este) | 87.811.157.118 (totales, 4 bits en expertos enrutados) | 98.304 tokens por peticion; 1.376.256 tokens de KV en MTP3 | KL 0,02455 nats frente a BF16; sin benchmarks de tarea | shapleymcg-license-1.0 | Hub, runtime vLLM/B12X custom |
| zai-org/GLM-5.3-Flash-BF16 (base) | no disponible | no disponible | Referencia BF16 de la medicion | no disponible | Hub (revision a6c167b62691b2bac901344b65cb651a70f53e43) |
| incoai/GLM-5.3-Flash-DFlash2 (cabeza especulativa) | no disponible | no disponible | Mejora la latencia C1 | CC-BY-NC-ND-4.0 | Hub, separado de la imagen |

No hay en la informacion proporcionada otros modelos cuantizados comparables de la misma familia ni alternativas de otros autores con metricas equivalentes.

## Limitaciones y advertencias

- Incompatibilidad con vLLM upstream: el runtime es un build personalizado y no funciona con la version estandar, lo que complica el mantenimiento y la portabilidad.
- Restriccion de hardware estricta: solo SM120 y en pareja TP2/EP2/DCP2; no hay perfiles para A100, H100 o una sola GPU.
- Licencia "other" (shapleymcg-license-1.0) enlazada a un repositorio externo; hay que revisarla antes de uso comercial. La cabeza DFlash2 externa esta bajo CC-BY-NC-ND-4.0, que prohibe uso comercial y obras derivadas.
- Metricas no verificadas: la KL de 0,02455 nats esta marcada como `verified: false`; es un dato declarado por el autor sobre un panel sellado de 25 ventanas, no un resultado de terceros independientes.
- Capacidad limitada a concurrencia: en el perfil DFlash2 solo cabe una peticion completa residente y las demas se encolan; las cifras C2/C4 no deben interpretarse como throughput.
- Alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de sesgo, toxicidad o tasas de alucinacion del modelo base ni de la version cuantizada.
- Idiomas: no se especifican idiomas soportados; la cuantizacion agresiva K4 en expertos enrutados puede degradar idiomas de baja representacion, aunque no hay mediciones que lo confirmen.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: el ecosistema de soporte y la comunidad son minimos.
- La extension `exllamav3_ext` no se distribuye compilada; hay que construirla para cada combinacion de PyTorch, CUDA y SM.

## Enlaces

- Hugging Face: https://huggingface.co/amesianx/GLM-5.3-Flash-tr3-4bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Cabeza especulativa DFlash2: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Dataset de fidelidad: https://huggingface.co/datasets/brandonmusic/GLM-5.3-Flash-BF16-Teacher-Logits
- Registro de mediciones: https://huggingface.co/datasets/malaiwah/quant-fidelity-registry
- Licencia ShapleyMCG 1.0: https://github.com/brandonmmusic-max/shapleymcg/blob/main/LICENSE
- Especificacion de fidelidad: https://github.com/malaiwah/glm53-flash-fidelity-suite/blob/main/docs/CARD-ANNOTATION-SPEC.md
- Repositorio de runtime: https://github.com/brandonmmusic-max/glm-5.3-flash-exl3-4bpw
- Compose multimodal: https://raw.githubusercontent.com/brandonmmusic-max/glm-5.3-flash-exl3-4bpw/main/runtime/compose.sm120-tp2.yaml
- Compose solo texto: https://raw.githubusercontent.com/brandonmmusic-max/glm-5.3-flash-exl3-4bpw/main/runtime/compose.sm120-tp2-language-only.yaml
- Script de servicio: https://raw.githubusercontent.com/brandonmmusic-max/glm-5.3-flash-exl3-4bpw/main/runtime/serve-glm53-sm120-tp2.sh
- Bundle de reproducibilidad R10: https://huggingface.co/amesianx/GLM-5.3-Flash-tr3-4bpw/tree/main/reproducibility/r10
- Revision previa inmutable del bundle: https://huggingface.co/amesianx/GLM-5.3-Flash-tr3-4bpw/revision/7c73450f05a151439d0f184f216b1eefcc394a31
