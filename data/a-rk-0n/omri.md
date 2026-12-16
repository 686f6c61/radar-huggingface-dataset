# a-rk-0n/omri

## Resumen

OMRI (Open LLM MRI) no es un modelo de lenguaje, sino una herramienta de software de código abierto (Apache-2.0) para interpretabilidad mecanística de modelos de lenguaje de pesos abiertos. Desarrollada por Mike Mantush y Arkon Research, implementa un protocolo de "escáner" de cinco niveles que analiza arquitecturas muy diversas: Transformers densos con GQA, atención de ventana deslizante (SWA), Multi-Head Latent Attention (MLA), MoE dispersos, modelos de espacio de estados selectivo (Mamba / Mamba-2), arquitecturas híbridas SSM-atención y redes matriciales recurrentes RWKV-7.

El proyecto se distribuye como paquete Python (`pip install omri`, alias `open-llm-mri`) y como inspector en Rust sin dependencias (`cargo install omri`), y su relevancia radica en ofrecer un protocolo vendor-neutral, reproducible y con control estadístico (intervalos de confianza bootstrap al 95% y corrección Benjamini-Hochberg FDR) para auditar causalmente modelos de pesos abiertos sin depender de un único proveedor o arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (herramienta de analisis); soporta Transformers GQA/SWA/MLA, MoE, Mamba/Mamba-2, hibridos SSM-Atencion y RWKV-7 |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el analisis de lags cubre Delta en [1, 4608]) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica; consume checkpoints HuggingFace (safetensors, FP16/FP32) y checkpoints nativos RWKV-7 (.pth) |

## Arquitectura y entrenamiento

OMRI no se entrena: es un protocolo de analisis estructurado en cinco niveles. El nivel 1 calcula el libro de bytes exacto y rangos espectrales en FP32 sin cuantizar (Stable Rank, Entropic Rank y Participation Ratio sobre cada matriz de mezcla de secuencia y de canal). El nivel 2 mide el kernel de memoria contrafactual K_KL(Delta) y el horizonte de gradiente mediante span-patching causal en lags de 1 a 4608 tokens frente a suelos de ruido en coma flotante. El nivel 3 aplica una lente cruda de norma exacta y una tuned lens afín con regularizacion ridge, respetando RMSNorm/LayerNorm, QK-Norm, escalado de logits y softcapping segun la arquitectura.

Los niveles 4 y 5 abordan causalidad y esparsidad: knockouts causales con preservacion de variedad (resample frente a zero), auto-reparacion Hydra, intervalos de confianza bootstrap (1000 remuestreos) y FDR de Benjamini-Hochberg con q < 0.01; ademas, auditorias de esparsidad estructural frente a esparsidad por contribucion (ReLU^2 frente a SwiGLU) y de suficiencia de estado de continuacion (WKV, Token-Shift, Conv1D, SWA, KV-cache). La implementacion en Rust permite inspeccionar cabeceras de tensores y libros de bytes sin dependencias.

## Capacidades

- Analisis de interpretabilidad mecanistica en cinco niveles sobre modelos de pesos abiertos.
- Soporte multiarquitectura: Transformers densos (GQA), SWA, MLA, MoE disperso, Mamba/Mamba-2, hibridos SSM-Atencion y RWKV-7.
- Auditoria de rangos espectrales en FP32 sin cuantizacion (Stable Rank, Entropic Rank, Participation Ratio).
- Medicion de memoria causal mediante span-patching en lags de hasta 4608 tokens.
- Lentes de interpretabilidad: raw lens de norma exacta y tuned lens afin con regularizacion ridge.
- Knockouts causales con preservacion de variedad y auto-reparacion Hydra, con bootstrap de 1000 muestras y control FDR.
- Auditoria de esparsidad estructural frente a contribucional (ReLU^2 vs SwiGLU) y de suficiencia de estado de continuacion.
- Inspeccion de cabeceras de tensores y libros de bytes en Rust sin dependencias.
- CLI Python (`omri`) que fija revisiones SHA de HuggingFace y exporta resultados a JSON.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.

## Casos de uso

- Auditoria de modelos de pesos abiertos antes de desplegarlos: ejecutar `omri --arch hf --model Qwen/Qwen2.5-3B --dtype float16` fijando la revision SHA para obtener un informe JSON reproducible de rangos espectrales y esparsidad utilizable en revisiones de seguridad o compliance.
- Investigacion en interpretabilidad mecanistica: usar el nivel 2 (kernel K_KL(Delta) y span-patching hasta 4608 tokens) para medir el horizonte causal efectivo de un Transformer o SSM y comparar arquitecturas en igualdad de condiciones.
- Comparativa de arquitecturas (Transformer vs Mamba vs RWKV-7): el protocolo vendor-neutral permite aplicar los mismos cinco niveles a familias distintas y contrastar Stable Rank, esparsidad y suficiencia de estado de continuacion.
- Validacion de tuned lens y raw lens: investigadores que quieran verificar si una lente reproduce fielmente la trayectoria de prediccion por capa pueden usar el nivel 3 con soporte de RMSNorm, QK-Norm y softcapping.
- Analisis de causalidad por capa con control estadistico: el nivel 4 (knockouts resample vs zero, Hydra, bootstrap 1000 y FDR q < 0.01) permite distinguir rutas causales reales de shocks de norma fuera de variedad en estudios de ablacion.
- Auditoria de checkpoints RWKV-7: el subcomando `omri --arch rwkv7_pth` con vocabulario `rwkv_vocab_v20230424.txt` permite revisar operadores DPLR y estado WKV en checkpoints nativos .pth.
- Integracion en pipelines de CI: el inspector Rust `omri inspect model.safetensors` se puede incorporar a validaciones automaticas de cabeceras y libros de bytes en repositorios de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No disponible: la informacion proporcionada no incluye requisitos de VRAM, GPU recomendadas ni latencia/throughput.
- El analisis se ejecuta sobre checkpoints HuggingFace en FP16/FP32 y checkpoints RWKV-7 (.pth); el nivel 1 requiere pesos sin cuantizar en FP32, lo que condiciona la memoria disponible segun el modelo auditado.
- El inspector Rust (`cargo install omri`) opera sobre cabeceras de tensores y libros de bytes, por lo que su coste de memoria es reducido frente al escaner Python.
- Opciones de despliegue: paquete Python `omri` (alias `open-llm-mri`) via PyPI y binario Rust via crates.io.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no describe herramientas comparables de interpretabilidad mecanistica ni sus especificaciones.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo, razonamiento ni soporta tool calling; cualquier uso como modelo fallara.
- El repositorio figura con 0 descargas y 0 likes en HuggingFace en el momento de la consulta, lo que indica adopcion nula o muy temprana.
- El nivel 1 exige pesos en FP32 sin cuantizar; auditar modelos grandes puede requerir memoria muy superior a la inferencia cuantizada.
- El analisis causal del nivel 2 esta acotado a lags Delta en [1, 4608]; fenomenos de contexto mas largo quedan fuera del protocolo.
- Los resultados dependen de la revision SHA del checkpoint auditado; no fijarla invalida la reproducibilidad.
- La licencia Apache-2.0 permite uso comercial y modificacion, pero no se especifican garantias ni soporte.
- Los campos de idiomas y pipeline no estan disponibles en la metadata de HuggingFace.
- La model card incluye afirmaciones de rigor estadistico (bootstrap 1000, FDR q < 0.01) que no han sido verificadas de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/a-rk-0n/omri
- Sitio web: https://a-rk-on.github.io (espejo: https://a-rk-0n.github.io)
- Repositorio GitHub: https://github.com/a-rk-on/omri
- Repositorio GitLab: https://gitlab.com/a-rk-on/omri
- Ecosistema Arkon: https://github.com/a-rk-on/arkon
- PyPI: `pip install omri` (alias `pip install open-llm-mri`)
- crates.io: `cargo install omri`
- ORCID del autor: https://orcid.org/0009-0004-8539-6661
