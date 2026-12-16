# a-rk-on/omri

## Resumen

OMRI (Open LLM MRI) no es un modelo de lenguaje en sentido estricto, sino una herramienta de escaneo y analisis de interpretabilidad mecanica de codigo abierto, distribuida bajo licencia Apache-2.0 por el autor a-rk-on (Mike Mantush / Arkon Research). Su proposito es inspeccionar modelos de lenguaje de pesos abiertos desde cinco niveles de profundidad, combinando analisis byte a byte, rangos espectrales, sondas causales contrafactuales, lentes afinadas por capa y auditorias de esparsidad estructural.

La herramienta cubre arquitecturas muy diversas: transformers densos con GQA, atencion de ventana deslizante (SWA), atencion latente multi-cabeza (MLA), MoE disperso, modelos de espacio de estados selectivo (Mamba y Mamba-2), arquitecturas hibridas SSM-atencion y redes recurrentes matriciales RWKV-7. Se distribuye como paquete de Python en PyPI (`pip install omri`, alias `open-llm-mri`) y como inspector Rust sin dependencias en crates.io (`cargo install omri`).

Su relevancia actual radica en que ofrece un protocolo reproducible y agnostico al proveedor para auditar modelos abiertos, algo poco comun en el ecosistema de interpretabilidad, donde la mayoria de utilidades estan acopladas a una arquitectura concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Herramienta de analisis (no es un modelo); soporta transformers GQA, SWA, MLA, MoE, Mamba/Mamba-2, hibridos SSM-atencion y RWKV-7 |
| Parametros totales | No disponible (no aplica: es un escaner) |
| Parametros activos | No aplica |
| Longitud de contexto | Analiza lags causales de hasta 4.608 tokens; ejemplo con RWKV-7 de contexto 8.192 |
| Tipos de cuantizacion | No disponible (trabaja sobre FP32 y FP16 en los analisis espectrales) |
| Idiomas soportados | No disponible (la propia herramienta no es multilingue; la model card incluye texto en ruso e ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (inspeccion Rust), checkpoints HuggingFace CausalLM y `.pth` nativos de RWKV-7 |

## Arquitectura y entrenamiento

OMRI no se entrena: es un conjunto de herramientas de analisis. Su protocolo se organiza en cinco niveles. El nivel 1 calcula el libro de bytes exacto de los parametros y rangos espectrales en FP32 sin cuantizar, incluyendo rango estable, rango entropico y ratio de participacion de cada matriz de mezcla de secuencia y de canal. El nivel 2 mide el nucleo de memoria contrafactual K_KL(Delta) mediante parcheo causal de spans en lags de 1 a 4.608 tokens frente a suelos de ruido en coma flotante.

El nivel 3 aplica una lente cruda de norma exacta y una lente afinada con regularizacion ridge, respetando RMSNorm/LayerNorm, QK-Norm, escalado de logits y softcapping propios de cada arquitectura. El nivel 4 ejecuta knockout causales que preservan la variedad (resample frente a zero) e incluye un mecanismo de autorreparacion denominado Hydra, con intervalos de confianza al 95% por bootstrap de 1.000 muestras y correccion FDR de Benjamini-Hochberg con q < 0,01. El nivel 5 mide esparsidad estructural y de contribucion (ReLU^2 frente a SwiGLU) y audita la suficiencia del estado de continuacion entre pasos (WKV, Token-Shift, Conv1D, SWA, KV-cache).

La implementacion Rust es un inspector de cabeceras de tensores y libro de bytes sin dependencias; la implementacion Python es el escaner causal completo. No se documentan datos de entrenamiento ni procesos de RLHF/DPO porque no aplican.

## Capacidades

- Escaneo de modelos CausalLM de HuggingFace fijados por SHA de revision, con seleccion de dtype (por ejemplo float16) y numero de sondas configurable.
- Auditoria completa del operador DPLR en checkpoints nativos RWKV-7 (`.pth`) con vocabulario externo.
- Calculo de rangos espectrales (rango estable, rango entropico, ratio de participacion) por matriz.
- Parcheo causal de spans con lags configurables hasta 4.608 tokens.
- Lentes de interpretabilidad por capa (cruda de norma exacta y afinada con ridge).
- Knockout causales con bootstrap y control de tasa de falsos descubrimientos.
- Auditoria de esparsidad estructural y de contribucion, y de suficiencia del estado de continuacion.
- Inspeccion de cabeceras de tensores y libro de bytes mediante CLI Rust sin dependencias.
- Soporte de arquitecturas: GQA, SWA, MLA, MoE, Mamba, Mamba-2, hibridos SSM-atencion y RWKV-7.
- Salida en JSON para integracion en pipelines reproducibles.

## Casos de uso

- Auditoria de modelos abiertos antes de desplegarlos en produccion: ejecutar `omri --arch hf --model <repo> --dtype float16 --n-probes 320` sobre un CausalLM fijado por SHA para obtener un informe JSON reproducible de rangos espectrales y comportamiento causal por capa.
- Investigacion en interpretabilidad mecanica: usar los knockout causales del nivel 4 con bootstrap y FDR para distinguir enrutamiento causal genuino de shock de norma fuera de la variedad en modelos densos o hibridos.
- Analisis de modelos SSM y recurrentes: el nivel 5 audita la suficiencia del estado de continuacion (WKV, Token-Shift, Conv1D, SWA, KV-cache), algo que los analisis basados solo en atencion no cubren.
- Comparativa de arquitecturas: escanear el mismo modelo base en variantes GQA, MLA o SWA para cuantificar diferencias en rango espectral y horizonte de gradiente.
- Verificacion de checkpoints RWKV-7: `omri --arch rwkv7_pth` con el vocabulario `rwkv_vocab_v20230424.txt` para auditar el operador DPLR de un checkpoint nativo.
- Integracion en CI/CD de modelos: el inspector Rust (`omri inspect model.safetensors`) permite validar cabeceras y libro de bytes sin dependencias en entornos de construccion.
- Docencia y formacion: el protocolo de cinco niveles sirve como marco estructurado para explicar analisis espectral, lentes por capa y causalidad en transformers y SSM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas comparativas de rendimiento del escaner ni de los modelos analizados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El escaner carga los pesos del modelo objetivo; en el ejemplo de la model card se usa `Qwen/Qwen2.5-3B` en float16, lo que requiere aproximadamente 6 GB de VRAM solo para los pesos, mas memoria para activaciones y sondas.
- GPU recomendadas: no disponibles de forma explicita; por el ejemplo con un modelo de 3B en FP16, una GPU consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) seria suficiente para modelos de ese tamano.
- Cabe en GPU consumer: si, para modelos de hasta aproximadamente 3B en FP16; modelos mayores requieren GPUs de datacenter (A100, H100) o cuantizacion.
- Opciones de despliegue: no aplica como servidor de inferencia; se usa como CLI (`omri`) en Python o Rust. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado herramientas comparables en la informacion proporcionada. OMRI se posiciona como un escaner de interpretabilidad agnostico al proveedor, pero no se ofrecen datos de comparacion con alternativas como TransformerLens, nnsight o SAELens.

| Herramienta | Tipo | Arquitecturas soportadas | Licencia | Disponibilidad |
|---|---|---|---|---|
| OMRI | Escaner de interpretabilidad en 5 niveles | GQA, SWA, MLA, MoE, Mamba/Mamba-2, hibridos, RWKV-7 | Apache-2.0 | PyPI y crates.io |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; cualquier expectativa de inferencia generativa es incorrecta.
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de idioma porque no aplican a una herramienta de analisis.
- El analisis espectral del nivel 1 se realiza en FP32 sin cuantizar, por lo que los resultados pueden no reflejar el comportamiento de versiones cuantizadas del modelo analizado.
- Los lags causales del nivel 2 estan acotados a 4.608 tokens; modelos con contextos mucho mayores no se auditan mas alla de ese horizonte en ese nivel.
- La herramienta esta en fase temprana: 0 descargas y 0 likes en HuggingFace en el momento de la consulta, sin pipeline declarado ni idiomas documentados.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de benchmarks publicados y de validacion externa desaconseja confiar en sus resultados como unica fuente en entornos de produccion.
- El proyecto depende de repositorios personales (GitHub y GitLab de a-rk-on) y de un ecosistema denominado arkon; la continuidad y el mantenimiento no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/a-rk-on/omri
- Web oficial: https://a-rk-on.github.io
- Mirror web: https://a-rk-0n.github.io
- GitHub: https://github.com/a-rk-on/omri
- GitLab: https://gitlab.com/a-rk-on/omri
- Ecosistema Arkon: https://github.com/a-rk-on/arkon
- PyPI: `pip install omri` (alias `open-llm-mri`)
- crates.io: `cargo install omri`
- ORCID del autor: https://orcid.org/0009-0004-8539-6661
