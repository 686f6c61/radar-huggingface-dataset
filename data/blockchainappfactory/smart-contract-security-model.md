# blockchainappfactory/smart-contract-security-model

## Resumen

`blockchainappfactory/smart-contract-security-model` es un modelo publicado por Blockchain App Factory orientado a la deteccion de vulnerabilidades, honeypots, exploits y spam en contratos inteligentes de multiples cadenas (Ethereum/Solidity y Solana). No es un modelo de lenguaje generativo al uso: la model card lo describe como un `PyTorch nn.Module` con `PyTorchModelHubMixin` (y un fallback en Python puro) que implementa un clasificador de riesgo de 14 caracteristicas y una cabeza de veredicto de 4 clases (`SAFE_CONTRACT`, `CAUTION_PRIVILEGED`, `HIGH_RISK_CONTRACT`, `CRITICAL_SCAM_HONEYPOT`).

El paquete combina ese clasificador con componentes de auditoria en vivo contra APIs de terceros (Mobula `/token/security`, RugCheck de Solana para autoridades mint/freeze/metadata y Alchemy NFT v3 Spam Registry) y un escaner estatico de codigo fuente Solidity que busca patrones como `delegatecall`, `selfdestruct`, `tx.origin`, superficies de reentrancy, minting arbitrario, backdoors de blacklist/freeze y setters de comisiones dinamicas.

Su relevancia es acotada pero concreta: ofrece una pre-comprobacion automatizada y de bajo coste antes de interactuar con un token o contrato, integrable en pipelines de analisis. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no publica datos de arquitectura, tamano ni entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `PyTorch nn.Module` con `PyTorchModelHubMixin` (clasificador de 14 caracteristicas + cabeza de veredicto de 4 clases); fallback en Python puro |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (libreria declarada: pytorch) |

## Arquitectura y entrenamiento

La model card describe un componente de inferencia basado en `PyTorch nn.Module` que expone un modelo de riesgo de 14 caracteristicas y una cabeza de clasificacion de 4 clases. Alrededor de ese nucleo se orquestan dos fuentes adicionales de senal: consultas a APIs on-chain (Mobula token security, RugCheck para autoridades de mint/freeze/metadata en Solana y Alchemy NFT v3 Spam Registry) y un analizador estatico de fuente Solidity que detecta `delegatecall`, `selfdestruct`, `tx.origin`, reentrancy, minting arbitrario, backdoors de blacklist/freeze y setters de fee dinamicos.

No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de las muestras, el proceso de etiquetado ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se detalla la funcion de perdida, el esquema de validacion ni metricas de evaluacion del clasificador.

## Capacidades

- Clasificacion de riesgo de contratos inteligentes en 4 categorias: `SAFE_CONTRACT`, `CAUTION_PRIVILEGED`, `HIGH_RISK_CONTRACT` y `CRITICAL_SCAM_HONEYPOT`.
- Modelo de riesgo basado en 14 caracteristicas, invocable como `nn.Module` de PyTorch.
- Auditoria de contratos en vivo mediante APIs externas: Mobula `/token/security`, RugCheck (autoridades mint, freeze y metadata en Solana) y Alchemy NFT v3 Spam Registry.
- Escaneo estatico de codigo fuente Solidity: deteccion de `delegatecall`, `selfdestruct`, `tx.origin`, superficies de reentrancy, minting arbitrario, backdoors de blacklist/freeze y setters de comisiones dinamicas.
- Deteccion de honeypots y de spam en tokens/NFT.
- Soporte multi-cadena declarado (Solidity/EVM y Solana).
- Ejecucion offline mediante el comando `demo-offline` del script `smart_contract_hf.py`.
- No se declaran capacidades de generacion de texto, razonamiento general, codigo generativo, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Pre-comprobacion de tokens antes de operar: el modelo consulta el endpoint `/token/security` de Mobula y el registro de spam de Alchemy para emitir un veredicto (`SAFE_CONTRACT` frente a `CRITICAL_SCAM_HONEYPOT`) antes de que un usuario o bot interactue con el activo.
- Filtrado de memecoins en Solana: el uso de RugCheck para inspeccionar autoridades de mint, freeze y metadata permite descartar tokens con autoridad de acunacion activa o congelacion de cuentas, un patron habitual en esquemas de salida temprana.
- Revision estatica en pipelines de CI/CD: el escaner de fuente Solidity detecta `delegatecall`, `selfdestruct`, `tx.origin` y superficies de reentrancy en cada pull request, bloqueando despliegues que introduzcan patrones peligrosos.
- Auditoria de contratos privilegiados: la clase `CAUTION_PRIVILEGED` y la deteccion de blacklist/freeze y setters de fee dinamicos permiten marcar contratos con poderes administrativos que podrian alterar comisiones o bloquear transferencias tras el despliegue.
- Analisis de riesgo en wallets y agregadores: el veredicto de 4 clases puede alimentar avisos en interfaces de intercambio o en extensiones de cartera antes de firmar una transaccion.
- Triaje previo a una auditoria profesional: al generar un `security_score` y un veredicto, el modelo sirve como primera pasada para priorizar que contratos requieren revision humana, tal como advierte el propio descargo de responsabilidad de la model card.
- Monitorizacion de spam en colecciones NFT: la integracion con Alchemy NFT v3 Spam Registry permite etiquetar colecciones fraudulentas en flujos de listado o indexado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El componente es un `nn.Module` de 14 caracteristicas y 4 clases, por lo que su huella en memoria es minima, pero no se publican cifras.
- GPU recomendadas: no disponible. La inferencia del clasificador es compatible con CPU; las auditorias en vivo dependen de llamadas HTTP a APIs externas.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano reducido del clasificador, aunque no hay datos oficiales.
- Opciones de despliegue: script Python (`smart_contract_hf.py`) con `pip install requests`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles. La latencia practica vendra dominada por las llamadas a Mobula, RugCheck y Alchemy, no por el calculo del modelo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card incluye un descargo explicito: se trata de una pre-comprobacion informativa y no sustituye a una auditoria profesional de contratos inteligentes.
- No se documenta el dataset de entrenamiento, por lo que no es posible evaluar sesgos, cobertura de patrones ni riesgo de falsos positivos o falsos negativos.
- El analisis estatico de Solidity se limita a los patrones enumerados (`delegatecall`, `selfdestruct`, `tx.origin`, reentrancy, minting arbitrario, blacklist/freeze, setters de fee); vulnerabilidades logicas o economicas mas complejas quedan fuera del alcance declarado.
- Las auditorias en vivo dependen de APIs de terceros (Mobula, RugCheck, Alchemy): su disponibilidad, limites de tasa y cambios de esquema afectan directamente al resultado.
- No hay informacion sobre idiomas soportados ni sobre el formato de pesos, lo que dificulta la reproducibilidad del componente entrenado.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (23 de diciembre de 2026), sin historial de mantenimiento ni versionado visible.
- La licencia MIT permite uso comercial, pero no se especifican terminos adicionales sobre los datos o APIs de terceros consultadas.
- No se declara pipeline en Hugging Face ni idiomas, lo que limita su descubrimiento y su integracion automatica en ecosistemas estandar.

## Enlaces

- Hugging Face: https://huggingface.co/blockchainappfactory/smart-contract-security-model
- Sitio del autor: https://www.blockchainappfactory.com/
