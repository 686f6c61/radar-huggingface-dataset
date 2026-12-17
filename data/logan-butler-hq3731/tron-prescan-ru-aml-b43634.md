# logan-butler-hq3731/tron-prescan-ru-aml-b43634

## Resumen

No se dispone de informacion que permita identificar un modelo de inteligencia artificial en el repositorio `logan-butler-hq3731/tron-prescan-ru-aml-b43634`. El contenido publicado en la model card describe una herramienta de analisis de direcciones TRON en idioma ruso, orientada a la verificacion previa de transacciones USDT TRC-20, la evaluacion de riesgo AML y la auditoria de permisos (aprovaciones) de contratos TRC-20. No se menciona ninguna arquitectura de red neuronal, parametros, dataset de entrenamiento ni pesos.

El artefacto se presenta como una especificacion de lectura de un registro publico de blockchain, con enlaces a un dominio externo (`troncheckhub.com`) para ejecutar el escaneo. Los tags declarados (`tron`, `trc20`, `usdt`, `blockchain-analytics`, `aml-screening`, `trc20-explorer`) refuerzan que se trata de contenido de analitica blockchain y no de un modelo de lenguaje o de vision.

Por tanto, esta ficha documenta el repositorio tal como aparece publicado, senalando explicitamente los campos que no estan disponibles. No debe interpretarse como la ficha de un modelo de IA: la informacion proporcionada no contiene datos de arquitectura, entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ru |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No disponible. La model card no describe ninguna arquitectura de red neuronal, proceso de entrenamiento, composicion de dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas de inferencia. El unico contenido tecnico presente es una tabla de parametros de escaneo de direcciones TRON (formato Base58 con prefijo T de 34 caracteres, recursos Energy/Bandwidth/TRX, evaluacion de riesgo AML y permisos TRC-20 activos), que corresponde a la especificacion funcional de una herramienta de consulta, no a un modelo entrenado.

Tampoco se documenta ningun pipeline de Hugging Face asociado (el campo `pipeline` figura como no disponible), lo que impide asignar la tarea de inferencia habitual (text-generation, text-classification, etc.).

## Capacidades

Las capacidades descritas en la model card corresponden a la herramienta de pre-escaneo, no a un modelo:

- Comprobacion de direccion TRON: validacion de suma de comprobacion Base58 con prefijo T, estado de activacion de la cuenta, saldo de TRX y recursos disponibles (Energy y Bandwidth).
- Evaluacion de riesgo AML para USDT TRC-20: analisis del historial de transferencias en busca de vinculos con direcciones sancionadas, mezcladores, exploits y clusters OTC de alto riesgo.
- Auditoria de permisos TRC-20: listado de contratos inteligentes con derecho de `transferFrom` sobre USDT y otros tokens TRC-20, destacando limites ilimitados (unlimited).
- Verificacion de multipropiedad: comprobacion de pesos de claves `owner` y `active` para detectar configuraciones de multifirma ajenas o suplantacion de permisos.
- Modo de solo lectura: el analisis se realiza sobre datos publicos de la blockchain TRON y no requiere claves privadas ni frase semilla.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: el contenido esta redactado en ruso (`ru`).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Verificacion previa a operaciones P2P y OTC de USDT TRC-20: antes de aceptar una transferencia, el usuario consulta la direccion de la contraparte para revisar su perfil de riesgo AML y evitar fondos vinculados a exploits, sanciones o mezcladores que puedan provocar el bloqueo del deposito en un exchange.
- Revision de aprovaciones ilimitadas de contratos TRC-20: el usuario enumera los contratos con permiso `transferFrom` sobre su USDT y revoca los que exceden lo necesario, reduciendo la exposicion ante un contrato comprometido.
- Auditoria de configuracion de multifirma: equipos que gestionan tesoreria en TRON comprueban los pesos de las claves `owner` y `active` para detectar cambios no autorizados en los permisos de firma.
- Diagnostico de recursos de red antes de una transaccion: se consultan Energy, Bandwidth y saldo de TRX para estimar si la operacion se cubrira con recursos disponibles o si habra que quemar TRX adicional.
- Validacion de direcciones en formularios de pago: integradores que aceptan TRC-20 pueden usar la comprobacion de suma de comprobacion Base58 y estado de activacion para rechazar direcciones mal formadas o cuentas inactivas.
- Flujos de cumplimiento en plataformas de intercambio: un servicio que recibe depositos puede consultar el perfil AML de la direccion emisora como paso previo a la acreditacion, aunque la model card no detalla integracion por API ni limites de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se describen pesos ni arquitectura de modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

La unica dependencia operativa mencionada es el acceso al dominio externo `troncheckhub.com` para ejecutar el escaneo sobre datos publicos de la blockchain TRON.

## Comparativa con modelos similares

No disponible. El repositorio no describe un modelo de IA y no se identifican alternativas comparables dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA: no hay pesos, arquitectura ni pipeline declarado, por lo que no es utilizable como modelo en frameworks de inferencia.
- La model card redirige a un dominio externo (`troncheckhub.com`) para realizar el escaneo; no se documenta el tratamiento de datos ni la independencia del servicio.
- El contenido esta exclusivamente en ruso, lo que limita su uso a lectores de ese idioma.
- La evaluacion de riesgo AML descrita es una heuristica sobre historial de transferencias; la model card no detalla metodologia, fuentes de listas sancionadas ni tasas de falsos positivos.
- No se especifican limites de uso, cuotas de API ni condiciones de servicio para uso comercial, mas alla de la licencia MIT declarada en los metadatos.
- El aviso de la propia model card insiste en no introducir frases semilla ni claves privadas; cualquier flujo que las solicite debe considerarse sospechoso.
- Las fechas de creacion y actualizacion del repositorio (diciembre de 2026) no permiten verificar antiguedad ni mantenimiento del contenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/logan-butler-hq3731/tron-prescan-ru-aml-b43634
- Herramienta enlazada desde la model card (segun el autor): https://troncheckhub.com/ru/?s=hf&c=aml
