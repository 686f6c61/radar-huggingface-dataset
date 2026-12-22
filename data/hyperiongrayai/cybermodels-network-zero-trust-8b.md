# HyperionGrayAI/cybermodels-network-zero-trust-8b

## Resumen

HyperionGrayAI/cybermodels-network-zero-trust-8b es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3-8B, desarrollado por Hyperion Gray dentro de su familia Cybermodels (version v0.4). El adaptador esta especializado en seguridad defensiva de redes: arquitectura Zero Trust segun NIST 800-207, mTLS, WireGuard/IPsec, nftables, BGP RPKI, DNSSEC/DoH/DoT y defensa DDoS con SYN/XDP. No es un modelo independiente, sino un adaptador de rango 8 con adaptacion dispersa sobre `lm_head` que se aplica sobre los pesos originales de Qwen3-8B.

El entrenamiento se realizo con una tecnica propia denominada "GPUless native averaged MeZO + pTPU VNNI", orientada a reducir requisitos de computo y a evitar fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion. El repositorio incluye ademas un indice SQLite FTS5 de referencias offline (`references.sqlite`), lo que convierte al conjunto en un sistema de recuperacion aumentada (RAG) listo para desplegar.

Su relevancia practica radica en que ofrece un especialista de seguridad defensiva pequeno y de bajo coste de adaptacion, con evaluacion publicada de train/test sin fuga, y con artefactos listos para `llama.cpp` (GGUF v3 LoRA). La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-8B; rango 8 con adaptacion dispersa en `lm_head` |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; no se debe inferir tamano de pesos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible explicitamente; se distribuye adaptador en safetensors y GGUF v3 LoRA |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT `adapter_model.safetensors`, `adapter_config.json`, `adapter.gguf` (GGUF v3 LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 sobre el transformer Qwen/Qwen3-8B. La adaptacion se aplica de forma dispersa sobre la capa `lm_head`, lo que reduce el numero de parametros entrenables y el coste de almacenamiento del adaptador. El repositorio incluye tambien un indice SQLite FTS5 (`references.sqlite`) con referencias fijadas para recuperacion offline, pensado para usarse junto con el adaptador en un flujo RAG.

El entrenamiento emplea una tecnica propia del autor denominada "GPUless native averaged MeZO + pTPU VNNI", que combina optimizacion sin gradientes (MeZO, zeroth-order optimization) con promediado nativo y aceleracion VNNI sobre pTPU. El autor declara explicitamente que no hay fuga de pasajes entre los splits de entrenamiento y de evaluacion (zero train/test passage leakage). No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto tecnico en ingles sobre seguridad defensiva de redes.
- Conocimiento especifico de arquitectura Zero Trust (NIST 800-207), mTLS, WireGuard/IPsec, nftables, BGP RPKI, DNSSEC/DoH/DoT y defensa DDoS con SYN/XDP.
- Integracion con recuperacion aumentada mediante el indice SQLite FTS5 incluido (`references.sqlite`), con resultados de evaluacion publicados en modo RAG.
- Respuestas ancladas en fuentes (source-grounded) gracias al diseno de entrenamiento y al indice de referencias.
- Soporte de despliegue en `llama.cpp` mediante el adaptador GGUF v3 LoRA incluido.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistencia en diseno de arquitecturas Zero Trust: el modelo puede responder consultas sobre segmentacion, politicas de identidad y verificacion continua conforme a NIST 800-207, apoyandose en el indice FTS5 para citar referencias concretas.
- Auditoria y redaccion de reglas de firewall: generacion y revision de reglas de nftables y politicas de filtrado, con explicacion de la logica de cada regla en un contexto de seguridad defensiva.
- Configuracion y diagnostico de VPN: asistencia en despliegues de WireGuard e IPsec, incluyendo parametros de cifrado, tuneles y resolucion de problemas de conectividad.
- Hardening de DNS: consultas sobre DNSSEC, DoH y DoT, validacion de cadenas de confianza y configuracion de resolutores seguros.
- Seguridad de enrutamiento BGP: explicacion y revision de configuraciones de RPKI, validacion de origenes y deteccion de anuncios sospechosos.
- Mitigacion de DDoS a nivel de red: recomendaciones sobre filtrado SYN y uso de XDP/eBPF para descarte temprano de trafico malicioso.
- Base de conocimiento interna para equipos SOC/NOC: despliegue como asistente RAG offline con el indice SQLite incluido, sin dependencia de servicios externos.

## Benchmarks y rendimiento

El autor publica una evaluacion held-out sin fuga de pasajes entre entrenamiento y test:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2147 | 37.63% | 37.87% | 3.823 | 3.824 |
| Con recuperacion FTS5 (`test-rag`) | 2906 | 89.95% | 90.98% | 0.771 | 0.729 |

La mejora del adaptador es marginal en modo cerrado (37.63% a 37.87% Top-1) y algo mayor en modo RAG (89.95% a 90.98% Top-1, con reduccion de NLL de 0.771 a 0.729). El grueso del rendimiento proviene de la recuperacion FTS5, no del adaptador por si solo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador LoRA es de rango 8 y muy pequeno, pero la inferencia requiere cargar el modelo base Qwen3-8B completo; el autor no publica cifras de VRAM.
- GPU recomendadas: no especificadas por el autor. El modelo base Qwen3-8B es de 8 mil millones de parametros, por lo que en la practica se requiere una GPU con memoria suficiente para el modelo base mas el adaptador, o bien ejecucion en CPU con `llama.cpp`.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende de la cuantizacion del modelo base, que no se detalla.
- Opciones de despliegue: `llama.cpp` (adaptador GGUF v3 LoRA incluido), PEFT sobre el modelo base Qwen3-8B. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador se apoya en Qwen/Qwen3-8B como base; cualquier comparativa con otros especialistas de seguridad defensiva requeriria datos de evaluacion que no se incluyen en la ficha.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente en ingles; no se garantiza calidad en castellano ni en otros idiomas.
- El alcance declarado es estrictamente seguridad defensiva y ingenieria de sistemas; el modelo no esta disenado para tareas ofensivas y su comportamiento fuera de ese dominio no esta evaluado.
- El rendimiento en modo cerrado es bajo (37.87% Top-1); el sistema depende criticamente del indice FTS5 y de la recuperacion para alcanzar el ~91% Top-1, por lo que en produccion debe desplegarse junto con `references.sqlite`.
- Riesgo de alucinacion en configuraciones de red y seguridad: aunque el entrenamiento es source-grounded, no se documentan mecanismos de verificacion en tiempo de inferencia.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones del modelo base Qwen3-8B, cuyos terminos y sesgos no se detallan en la ficha.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir tamanos de pesos ni requisitos de VRAM a partir de el.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no asumir su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-network-zero-trust-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
