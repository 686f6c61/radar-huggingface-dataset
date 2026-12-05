# eriwar/qwen2.5-coder-1.5b-solana-operator

## Resumen

Qwen2.5-Coder-1.5B Solana operator (v2) es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen2.5-Coder-1.5B-Instruct, publicado por el usuario eriwar en Hugging Face. No es un asistente general de Solana: es un modelo de tarea especifica entrenado para transformar una peticion de operacion multi-paso sobre Solana, junto con una descripcion del entorno, en exactamente un script bash que la ejecute contra un validador local e imprima evidencia etiquetada de cada paso.

El modelo parte de la arquitectura transformer densa de Qwen2.5 con 1.543.714.304 parametros (aproximadamente 1,5 mil millones) y hereda la ventana de contexto de 32.768 tokens del modelo base. Su interes practico reside en el formato de salida: un unico bloque bash cercano, con un contrato explicito de codigos de salida, verificacion de errores esperados y derivacion determinista de claves, lo que lo hace util para automatizar pruebas de integracion sobre programas Anchor.

La revision v2 amplia el alcance respecto a v1: peticiones de 1.500 a 6.000 caracteres con varios casos etiquetados, entrenamiento sobre 24 programas Anchor generados con identificadores aleatorios y evaluacion sobre 7 programas no vistos. Se distribuye bajo licencia Apache 2.0 y solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2), decoder-only |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta 32.768 tokens, dato no confirmado para este fine-tune) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en el momento de la consulta) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune SFT del checkpoint instruct de Qwen2.5-Coder-1.5B, que emplea una arquitectura transformer decoder-only con atencion causal estandar. No se documentan cambios estructurales sobre el modelo base: el ajuste se centra en el formato de salida y en el dominio (CLI de Solana, Anchor, helpers propios del entorno). El entrenamiento se realizo sobre 440 scripts de entrenamiento, segun se desprende de la medicion de comandos que reporta la model card, y se evaluo sobre 58 respuestas retenidas.

La innovacion principal no es arquitectonica sino de contrato de salida. Los scripts generados deben cumplir reglas estrictas: exactamente un bloque bash cercado y nada mas; cada paso etiquetado se ejecuta y su resultado se imprime bajo su etiqueta (valores solicitados, firma de transaccion y, en caso de error, nombre, codigo y programa que lo lanzo); una llamada que se espera que falle cuenta como resultado valido si falla dentro del programa con el error esperado; el codigo de salida es 0 solo si todas las llamadas esperadas como exitosas lo fueron y todas las esperadas como fallidas fallaron como se preveia; las claves se derivan de forma determinista mediante sha256 de una etiqueta fija como semilla ed25519 o secp256k1. Respecto a v1, se elimino el objetivo de brevedad y se cambiaron los valores por defecto de generacion a decodificacion greedy con repetition_penalty 1.0, ya que v1 usaba top_k 20 y repetition_penalty 1.1, lo que provocaba errores de ortografia en nombres.

## Capacidades

- Generacion de scripts bash de un solo bloque para operaciones multi-paso sobre un validador local de Solana.
- Manejo de peticiones largas de 1.500 a 6.000 caracteres con varios casos etiquetados.
- Generalizacion a programas Anchor no vistos durante el entrenamiento (evaluado en 7 programas nuevos de 24 generados).
- Uso de la CLI de Agave (`solana`, `solana-keygen`) y de utilidades estandar (`jq`, `curl`, `node` con `@solana/web3.js`, `sed`, `tail`, `grep`, `tr`, `base64`, `xxd`, `mkdir`, `dirname`).
- Uso de helpers especificos del entorno (`sol-call`, `sol-account`, `sol-pda`, `sol-tx`, `sol-deploy`, `eth-sign`, `eth-recover`, `sha256`, `keccak256`) con argumentos y salida JSON documentados.
- Verificacion de errores esperados: distingue fallos dentro del programa (con nombre, codigo y programa) de fallos en la construccion de la transaccion.
- Derivacion determinista de claves a partir de etiquetas fijas, de modo que una segunda ejecucion en un entorno limpio produce las mismas direcciones.
- No dispone de tool calling nativo, modo thinking, vision ni audio; su "herramienta" es la generacion de scripts que invocan comandos del sistema.

## Casos de uso

- Pruebas de integracion de programas Anchor: el modelo recibe la descripcion del entorno y una peticion con varios casos (exito y error esperado) y devuelve un script que despliega, invoca y verifica cada caso, imprimiendo la evidencia necesaria para revisar el resultado.
- Automatizacion de smoke tests en CI: el script generado devuelve codigo de salida 0 solo si todos los casos se comportan como se espera, lo que permite integrarlo directamente como paso de un pipeline sin parsear la salida.
- Validacion de errores personalizados: el modelo comprueba que una llamada falla dentro del programa con el error esperado (nombre, codigo y programa emisor, incluso a traves de CPI), lo que resulta util para verificar la logica de errores de un programa.
- Reproduccion de entornos de prueba: gracias a la derivacion determinista de claves (sha256 de una etiqueta como semilla), un mismo script ejecutado en un entorno limpio recrea las mismas direcciones, lo que facilita la depuracion reproducible.
- Verificacion de PDAs: las direcciones dadas por sus semillas se derivan con `sol-pda`, lo que permite comprobar que las cuentas PDA calculadas por el programa coinciden con las esperadas.
- Consulta de estado on-chain en pruebas: el script puede leer cuentas (`solana account --output json`, `sol-account`), balances e historial de transacciones, y filtrar los campos con `jq` antes de imprimirlos.
- Pruebas de firma y recuperacion con curvas alternativas: los helpers `eth-sign`, `eth-recover`, `sha256` y `keccak256` permiten cubrir flujos que combinan ed25519 y secp256k1 dentro del mismo script.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en fp16 (aproximadamente 3,1 GB para 1.543.714.304 parametros) cabe holgadamente en GPUs de consumo; en cuantizacion de 8 bits o 4 bits el requisito baja a rangos de 1,6 GB y 0,8-1 GB respectivamente, aunque el repo solo publica safetensors en el momento de la consulta.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, con mayor throughput en las de数据中心.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas en fp16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp, Ollama o vLLM si se generan pesos GGUF o se sirve el checkpoint safetensors, aunque estas ultimas no se citan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eriwar/qwen2.5-coder-1.5b-solana-operator | 1.543.714.304 | no disponible | Scripts bash para operaciones Solana/Anchor | apache-2.0 | Hugging Face (125 descargas) |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.500 millones (aprox.) | 32.768 tokens (modelo base) | Codigo general e instrucciones | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7.000 millones (aprox.) | 32.768 tokens (modelo base) | Codigo general, mayor capacidad | apache-2.0 | Hugging Face |

La comparacion con el modelo base es la mas directa: este fine-tune sacrifica generalidad (solo genera scripts para su contrato y su entorno de helpers) a cambio de adherencia al formato y cobertura de casos de error. Frente a un modelo de 7B, el de 1,5B ofrece menor capacidad de razonamiento general pero menor coste de inferencia y despliegue en hardware modesto.

## Limitaciones y advertencias

- Modelo de tarea especifica: no es un asistente general de Solana ni de programacion; fuera de su formato de peticion y su contrato de salida su utilidad es limitada.
- Dependencia de helpers no estandar: los scripts invocan `sol-call`, `sol-account`, `sol-pda`, `sol-tx`, `sol-deploy`, `eth-sign`, `eth-recover`, `sha256` y `keccak256`, que no forman parte de una instalacion estandar de Solana; para reutilizar el modelo en otro entorno hay que proporcionar equivalentes con los mismos argumentos y salida JSON.
- Dependencia de convenciones de entorno concretas: RPC en `http://127.0.0.1:8899`, claves en `/keys/dev0.json` a `/keys/dev3.json`, artefactos en `/artifacts` y directorio de trabajo `/work`; desviarse de estas rutas puede degradar la calidad de los scripts.
- Solo idioma ingles declarado; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinacion en nombres de campos, instrucciones o errores de programas Anchor no vistos, aunque el entrenamiento con identificadores aleatorios busca mitigarlo.
- Entrenado sobre 24 programas Anchor generados y evaluado en 7 no vistos; la transferencia a programas reales de mayor complejidad no esta documentada.
- No se han publicado benchmarks cuantitativos, por lo que no hay evidencia publica de tasas de exito mas alla de la evaluacion cualitativa descrita en la model card.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre los scripts generados (que ejecutan comandos y transfieren fondos en un validador) recae en quien los despliega; conviene revisarlos antes de ejecutarlos en entornos con valor real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eriwar/qwen2.5-coder-1.5b-solana-operator
- Revision v1: https://huggingface.co/eriwar/qwen2.5-coder-1.5b-solana-operator/tree/v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
