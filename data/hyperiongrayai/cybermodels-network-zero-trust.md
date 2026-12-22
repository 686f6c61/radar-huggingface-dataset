# HyperionGrayAI/cybermodels-network-zero-trust

## Resumen

HyperionGrayAI/cybermodels-network-zero-trust (v0.4) es un adaptador LoRA de PEFT especializado en seguridad defensiva de redes, desarrollado por Hyperion Gray sobre el modelo base Qwen/Qwen3-Coder-Next. Cubre arquitecturas Zero Trust segun NIST 800-207, mTLS, WireGuard/IPsec, nftables, BGP RPKI, DNSSEC/DoH/DoT y defensa DDoS con SYN/XDP. El adaptador se entrena con una tecnica propietaria denominada "GPUless native averaged MeZO + pTPU VNNI", con adaptacion dispersa de rango 8 sobre `lm_head` y sin fuga de pasajes entre los splits de entrenamiento y evaluacion.

El modelo resuelve un problema concreto: dotar a un modelo de codigo generalista de conocimiento tecnico verificable y "source-grounded" en seguridad de redes, evitando respuestas genericas o inventadas. Es relevante porque demuestra un enfoque de especializacion de bajo coste (LoRA de rango 8, entrenamiento sin GPU mediante MeZO) combinado con recuperacion offline mediante un indice SQLite FTS5, lo que permite desplegar asistentes tecnicos de seguridad con trazabilidad de fuentes en entornos con recursos limitados.

El repositorio incluye el adaptador (`adapter_model.safetensors`), la configuracion PEFT, el indice de referencia FTS5 (`references.sqlite`), resultados exactos de evaluacion held-out y metadatos de procedencia (`release.json`). El tamano del repositorio es de 0.0 GB, coherente con un adaptador LoRA de rango bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3-Coder-Next; adaptacion dispersa de rango 8 en `lm_head` |
| Parametros totales | no disponible (adaptador LoRA; depende del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen/Qwen3-Coder-Next) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT adapter), mas `adapter_config.json` y `references.sqlite` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de PEFT acoplado al modelo base Qwen/Qwen3-Coder-Next, con una adaptacion dispersa de rango 8 aplicada sobre la capa `lm_head`. El entrenamiento utiliza una tecnica descrita por el autor como "GPUless native averaged MeZO + pTPU VNNI", es decir, optimizacion sin memoria de gradiente (MeZO, zeroth-order optimization) ejecutada sobre hardware con soporte pTPU/VNNI, lo que permite ajustar el modelo sin GPUs dedicadas. El diseno garantiza ausencia de fuga de pasajes entre el conjunto de entrenamiento y el conjunto de evaluacion held-out.

El conocimiento se apoya en un indice de referencia offline en SQLite con busqueda de texto completo FTS5 (`references.sqlite`), que se usa en modo RAG para fundamentar las respuestas. La tematica es estrictamente defensiva: arquitectura Zero Trust (NIST 800-207), mTLS, WireGuard/IPsec, nftables, BGP RPKI, DNSSEC/DoH/DoT y mitigacion DDoS con SYN/XDP. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto tecnico en ingles sobre seguridad defensiva de redes.
- Conocimiento especifico de Zero Trust (NIST 800-207), mTLS, WireGuard, IPsec, nftables, BGP RPKI, DNSSEC, DoH/DoT y defensa DDoS con SYN/XDP.
- Respuestas fundamentadas en fuentes mediante recuperacion FTS5 sobre el indice SQLite incluido (modo RAG).
- Especializacion sobre un modelo de codigo (Qwen3-Coder-Next), por lo que hereda capacidades de generacion de codigo y configuracion de sistemas del modelo base.
- Soporte de tool calling, function calling y comportamiento de agente: no disponible explicitamente en la informacion proporcionada (depende del modelo base).
- Capacidades multilingues: limitadas al ingles segun la model card (idioma declarado: en).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia en arquitectura Zero Trust: el modelo puede guiar el diseno de segmentacion y politicas de acceso segun NIST 800-207, apoyandose en el indice FTS5 para citar fuentes concretas y evitar recomendaciones inventadas.
- Generacion y revision de reglas de firewall: util para redactar y auditar reglas de nftables en entornos Linux, con el modelo base de codigo aportando sintaxis correcta y el LoRA aportando criterio de seguridad defensiva.
- Configuracion de VPN segura: soporte para desplegar y revisar tuneles WireGuard e IPsec/mTLS, incluyendo parametros criptograficos y buenas practicas.
- Hardening de resolucion DNS: ayuda a configurar DNSSEC, DoH y DoT, y a diagnosticar problemas de validacion de firmas y cadena de confianza.
- Proteccion de enrutamiento BGP: asistencia en la configuracion de RPKI y filtros de prefijos para prevenir secuestros de rutas.
- Mitigacion DDoS a nivel de red: guia para implementar defensas SYN y filtrado con XDP/eBPF en servidores Linux.
- Formacion tecnica interna: como asistente RAG en portales de documentacion de seguridad, respondiendo con trazabilidad a las fuentes indexadas en `references.sqlite`.

## Benchmarks y rendimiento

Evaluacion held-out publicada por el autor (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2147 | 35.96% | 36.42% | 3.488 | 3.470 |
| Con recuperacion FTS5 (`test-rag`) | 2906 | 88.33% | 89.78% | 0.621 | 0.577 |

La mejora del adaptador LoRA sobre el modelo base es modesta en modo cerrado (+0.46 puntos de Top-1) y algo mayor en modo RAG (+1.45 puntos de Top-1, con reduccion de NLL de 0.621 a 0.577). El salto principal de rendimiento proviene de la recuperacion FTS5, que eleva el Top-1 de ~36% a ~90%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen/Qwen3-Coder-Next y de la cuantizacion elegida.
- GPU recomendadas: no disponible; el adaptador LoRA es ligero (rango 8) y no anade requisitos significativos sobre el modelo base.
- Cabe en GPU consumer: no disponible; depende del tamano del modelo base.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT (carga mediante `PeftModel` sobre el modelo base). No se especifican opciones de servidor (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Nota: el entrenamiento se realizo sin GPU ("GPUless"), pero la inferencia requiere cargar el modelo base completo.

## Comparativa con modelos similares

No se han identificado modelos comparables directos en la informacion proporcionada. Como referencia estructural, el adaptador se apoya en Qwen/Qwen3-Coder-Next (modelo base de codigo) y comparte categoria con otros adaptadores LoRA de especializacion en dominios tecnicos, pero no se dispone de datos de parametros, contexto ni rendimiento de alternativas concretas para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cybermodels-network-zero-trust | no disponible (LoRA r-8 sobre Qwen3-Coder-Next) | no disponible | Top-1 89.78% con FTS5 (held-out propio) | apache-2.0 | Hugging Face (6 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ambito estrictamente defensivo: el modelo esta entrenado para seguridad defensiva y sistemas; no debe usarse para generar contenido ofensivo o exploits.
- Idioma: solo ingles declarado (`en`); el rendimiento en castellano no esta garantizado.
- Rendimiento en modo cerrado limitado: sin recuperacion FTS5, el Top-1 es de ~36%, por lo que el uso en produccion deberia combinar el adaptador con el indice `references.sqlite` o un sistema RAG equivalente.
- Dependencia del modelo base: el adaptador no es autonomo; requiere cargar Qwen/Qwen3-Coder-Next, con los requisitos de hardware y licencia de este.
- Riesgo de alucinacion: aunque el entrenamiento busca fundamentar respuestas en fuentes, el modelo sigue siendo un LLM generativo y puede producir afirmaciones incorrectas, especialmente fuera del ambito cubierto.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base.
- Madurez: version v0.4 con 6 descargas y 0 likes; el ecosistema de evaluacion es propio del autor y no hay validacion independiente publicada.
- El indice `references.sqlite` es offline y fijo; no se actualiza automaticamente con nuevas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-network-zero-trust
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
