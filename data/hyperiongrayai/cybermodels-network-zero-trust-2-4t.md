# HyperionGrayAI/cybermodels-network-zero-trust-2.4t

## Resumen

HyperionGrayAI/cybermodels-network-zero-trust-2.4t (v0.4) es un adaptador LoRA de PEFT orientado a seguridad defensiva de redes, publicado por HyperionGrayAI sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`. Cubre un dominio acotado: arquitectura Zero-Trust segun NIST 800-207, mTLS, WireGuard/IPsec, nftables, BGP RPKI, DNSSEC/DoH/DoT y defensa DDoS con SYN/XDP. El adaptador se ha entrenado con una tecnica denominada GPUless native averaged MeZO junto con pTPU VNNI, con adaptacion sparse de rango 8 sobre `lm_head` y sin fuga de pasajes entre los splits de entrenamiento y de evaluacion.

El repo incluye, ademas del adaptador (`adapter_model.safetensors` y `adapter_config.json`), un indice de referencia offline en SQLite FTS5 (`references.sqlite`), los resultados exactos de evaluacion en `eval/scores.json` y metadatos de procedencia en `release.json`. La evaluacion publicada muestra que, sin recuperacion, el LoRA no mejora al base (38,60 % frente a 39,10 % de top-1), mientras que con recuperacion FTS5 alcanza un 93,16 % de top-1 y reduce la NLL de 0,549 a 0,432. Es decir, el valor practico del modelo depende de emparejarlo con el indice de referencia incluido.

El modelo esta etiquetado con licencia Apache 2.0, solo en ingles, y el repositorio ocupa 0,0 GB, lo que confirma que se distribuye unicamente el adaptador y no los pesos completos. Su relevancia actual es limitada pero concreta: es un ejemplo de especializacion de dominio de bajo coste (entrenamiento sin GPU, adaptador de rango bajo) para asistencia tecnica en seguridad defensiva con recuperacion documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`; adaptacion sparse de rango 8 en `lm_head` |
| Parametros totales | No disponible (solo se distribuye el adaptador; el tamano del modelo base no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de PEFT, no un modelo completo. Se aplica sobre `hyperiongray/qwennifer-flash-2.4t` y adapta `lm_head` con una actualizacion sparse de rango 8. El entrenamiento se realizo con una tecnica descrita por el autor como GPUless native averaged MeZO (zeroth-order optimization) combinada con pTPU VNNI, lo que implica un proceso de ajuste sin GPU dedicada y con cuantizacion/vectorizacion de enteros en el backend de computo. La model card indica explicitamente que no hay fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion (zero passage leakage).

El alcance tematico es estricto: conocimiento de seguridad defensiva y ingenieria de sistemas de red. El repo incluye un indice offline SQLite FTS5 (`references.sqlite`) con los pasajes de referencia, lo que sugiere que el flujo previsto es recuperacion aumentada (RAG) sobre ese indice antes de la generacion. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles sobre dominios de seguridad de red: Zero-Trust (NIST 800-207), mTLS, WireGuard, IPsec, nftables, BGP RPKI, DNSSEC, DoH/DoT y mitigacion DDoS con SYN/XDP.
- Respuesta aumentada por recuperacion (RAG) usando el indice FTS5 incluido en el repositorio.
- Conocimiento tecnico de arquitectura y configuracion de seguridad defensiva, orientado a consultas de ingenieria.
- Alcance restringido a seguridad defensiva; no se declaran capacidades ofensivas.
- No se documentan tool calling, function calling, soporte de agentes, modo de razonamiento explicito ni capacidades multimodales (vision o audio).

## Casos de uso

- Asistente interno de arquitectura Zero-Trust: el modelo responde consultas sobre segmentacion, politicas de identidad y diseno de perimetros segun NIST 800-207, apoyandose en el indice FTS5 para citar pasajes concretos.
- Revision de configuraciones de firewall y nftables: dado un conjunto de reglas, el modelo puede explicar su efecto y senalar riesgos de exposicion, siempre que la consulta se acompanie de recuperacion sobre `references.sqlite`.
- Soporte a operaciones de VPN: ayuda a diagnosticar y documentar configuraciones de WireGuard e IPsec (cifrados, tuneles, claves y rutas) en entornos corporativos.
- Hardening de DNS: asistencia en la configuracion de DNSSEC, DoH y DoT, explicando validacion de firmas y modos de resolucion segura.
- Planificacion de seguridad de enrutamiento: consultas sobre BGP RPKI, validacion de origenes y mitigacion de secuestros de prefijos.
- Documentacion de mitigacion DDoS: generacion de guias tecnicas sobre defensa SYN y filtrado con XDP, orientadas a equipos de infraestructura.
- Base para un asistente RAG de seguridad defensiva: el adaptador esta disenado para combinarse con el indice de referencia, de modo que la calidad de respuesta depende del pipeline de recuperacion (93,16 % de top-1 con FTS5 frente a 38,60 % sin recuperacion).

## Benchmarks y rendimiento

Evaluacion held-out publicada por el autor (sin fuga de pasajes entre entrenamiento y test):

| Condicion | Tokens | Base top-1 | LoRA top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 2179 | 39,10 % | 38,60 % | 3,183 | 3,142 |
| Con recuperacion FTS5 (`test-rag`) | 2938 | 92,92 % | 93,16 % | 0,549 | 0,432 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador es de rango bajo y ocupa una fraccion minima del repositorio (0,0 GB), pero el consumo real depende del modelo base `qwennifer-flash-2.4t`, cuyas dimensiones no se detallan.
- GPU recomendadas: no disponible por falta de datos del modelo base.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, es compatible con el ecosistema Hugging Face Transformers + PEFT; para inferencia de alto rendimiento se podria servir con vLLM o TGI si el modelo base lo soporta, aunque no hay documentacion al respecto en la informacion disponible.
- Latencia y throughput: no disponibles.
- Nota: el entrenamiento se realizo con un metodo calificado como GPUless (MeZO + pTPU VNNI), lo que no implica que la inferencia pueda ejecutarse sin GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-network-zero-trust-2.4t | LoRA PEFT sobre qwennifer-flash-2.4t | No disponible | No disponible | 93,16 % top-1 con FTS5 (held-out propio) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Modelos de seguridad defensiva de proposito general | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria; la informacion proporcionada no incluye modelos comparables con metricas equivalentes.

## Limitaciones y advertencias

- El adaptador no mejora al modelo base en modo cerrado: en `test-closed` el top-1 del LoRA (38,60 %) es ligeramente inferior al del base (39,10 %). Su utilidad practica esta ligada a la recuperacion sobre `references.sqlite`.
- Solo soporta ingles (`en`); no hay soporte multilingue declarado.
- El alcance esta limitado a seguridad defensiva y sistemas de red; fuera de ese dominio no hay garantia de calidad.
- Riesgo de alucinacion: no se documentan mecanismos de calibracion ni de abstenccion; las respuestas tecnicas sobre configuraciones de seguridad deben verificarse antes de aplicarse en produccion.
- No se dispone de informacion sobre sesgos, longitud de contexto efectiva ni comportamiento en conversaciones multi-turno.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; el modelo base puede tener condiciones adicionales no detalladas en la informacion disponible.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion independiente.
- El tamano del repo (0,0 GB) indica que no se incluyen los pesos completos; es necesario descargar el modelo base por separado.
- Las etiquetas incluyen `gpuless` y `ptpu`, pero no se documenta si la inferencia requiere hardware especifico.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-network-zero-trust-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
- Modelo base: `hyperiongray/qwennifer-flash-2.4t` (sin URL directa en la informacion disponible)
