# fdkevin/Qwen3.8-Flash-Next-W3GuW4Dn-AutoRound

## Resumen

Qwen3.8-Flash-Next-W3GuW4Dn-AutoRound es una cuantizacion de precision mixta del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario fdkevin mediante la herramienta Intel AutoRound. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mezcla de expertos), cuantizado en un esquema hibrido que combina W3A16-G64 en las proyecciones gate/up de los expertos y W4A16-G128 en las proyecciones down, manteniendo en BF16 las capas criticas (embeddings, lm_head, torre de vision, routers del MoE y atenciones).

El modelo base cuenta con 19.709.692.211 parametros totales segun los pesos en safetensors, y el repositorio cuantizado ocupa 70,2 GB. La cuantizacion esta pensada para ejecutarse con XeDeek, un runtime que reempaqueta sin perdida los pesos AutoRound simetricos para encajar los 10.240 expertos del MoE en los 16 GB de VRAM de una Intel Arc A770, y tambien es compatible con cargadores estandar de Intel AutoRound (auto_round:auto_gptq).

Su relevancia actual radica en que permite desplegar un modelo MoE multimodal de gran tamano en hardware de consumo Intel, algo poco habitual, manteniendo en BF16 los modulos que mas afectan al razonamiento, la generacion de codigo y la precision multimodal. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con MTP nativo, Hyper-Connections, PLE/Engram, atencion QSA y linear_attn (GDN) |
| Parametros totales | 19.709.692.211 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta: W3A16-G64 (gate/up de expertos), W4A16-G128 (down de expertos), BF16 en capas protegidas; AutoRound simetrico (sym=True, scale_dtype=float16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), empaquetado auto_round:auto_gptq |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer MoE multimodal que procesa imagen y texto. La model card de la cuantizacion menciona componentes especificos: un modulo MTP (multi-token prediction) nativo, Hyper-Connections, PLE/Engram, routers MoE, atencion QSA (self_attn) y linear_attn basada en GDN. Todos estos modulos, junto con embed_tokens, lm_head, la torre de vision (model.visual.*) y el shared_expert del MLP, se mantienen en BF16 durante la cuantizacion para preservar la precision.

El proceso de cuantizacion emplea Intel AutoRound con ajuste SignSGD de 50 iteraciones, 128 muestras, longitud de secuencia 2048 y tamano de lote 4. Se clasificaron 1289 modulos en total: 48 en W4A16-G128, 48 en W3A16-G64 y 1193 protegidos en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional en formato multi-turno.
- Procesamiento multimodal image-text-to-text: entrada de imagenes junto con texto.
- Generacion de codigo y matematicas (la model card indica que las capas criticas se protegen en BF16 para preservar razonamiento y coding).
- Prediccion multi-token nativa (MTP) en el modelo base.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue de un MoE multimodal en GPU de consumo Intel: gracias al reempaquetado de XeDeek, los 10.240 expertos caben en 16 GB de VRAM de una Arc A770, lo que permite ejecutar localmente un modelo de ~19,7 mil millones de parametros en hardware asequible.
- Asistentes con entrada de imagen: al ser image-text-to-text, sirve para describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados en un flujo conversacional.
- Prototipado de razonamiento y codigo en estaciones de trabajo: las capas de atencion, routers y mlp.shared_expert se mantienen en BF16, lo que reduce la degradacion en tareas de generacion de codigo respecto a una cuantizacion uniforme.
- Investigacion sobre cuantizacion de precisión mixta: el esquema w3gu-w4dn (W3 en gate/up, W4 en down) es un caso de estudio reproducible para medir el impacto de distintas precisiones por tipo de proyeccion en modelos MoE.
- Evaluacion de runtimes Intel: util para comparar el rendimiento de XeDeek frente a cargadores AutoRound estandar (auto_round:auto_gptq) sobre el mismo checkpoint.
- Servicio de inferencia compatible con endpoints: el tag endpoints_compatible sugiere integracion en plataformas de serving que consumen checkpoints de transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 70,2 GB, pero el runtime XeDeek declara que el modelo cabe en 16 GB de VRAM en una Intel Arc A770 gracias al reempaquetado sin perdida de los expertos cuantizados.
- GPU recomendadas: Intel Arc A770 (16 GB) como objetivo declarado; el resto de GPU no se especifica en la informacion disponible.
- Cabe en GPU de consumo: si, al menos en Intel Arc A770 segun la model card.
- Opciones de despliegue: XeDeek (pull, daemon start, use) y cargadores estandar de Intel AutoRound (auto_round:auto_gptq) con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-W3GuW4Dn-AutoRound | 19,7 B (MoE) | no disponible | W3A16-G64 + W4A16-G128 + BF16 | Apache-2.0 | Hugging Face, runtime XeDeek |
| Qwen/Qwen3.8-Flash-Next (base) | 19,7 B (MoE) | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion W3A16 en las proyecciones gate/up introduce perdida de precision frente al modelo base en BF16; el impacto real en benchmarks no se documenta.
- El rendimiento optimo depende de XeDeek; con cargadores AutoRound estandar el empaquetado puede no aprovechar el mismo ahorro de VRAM.
- No se especifican los idiomas soportados, lo que impide garantizar cobertura multilingue.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad del modelo base o de la version cuantizada.
- El repositorio tiene 0 descargas y 1 like, por lo que carece de validacion comunitaria.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen3.8-Flash-Next antes de uso comercial en produccion.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita la planificacion de cargas con ventanas largas.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/fdkevin/Qwen3.8-Flash-Next-W3GuW4Dn-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Revision del modelo base: 812d96e10a0dd82b69d749e68693698cf6c36daa
