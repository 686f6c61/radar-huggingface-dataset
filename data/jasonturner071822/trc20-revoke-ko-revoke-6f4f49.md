# jasonturner071822/trc20-revoke-ko-revoke-6f4f49

## Resumen

El repositorio `jasonturner071822/trc20-revoke-ko-revoke-6f4f49` no contiene un modelo de inteligencia artificial: es un paquete de documentación en coreano que describe un servicio de auditoría de permisos (allowances) de tokens TRC-20 en la red TRON, con foco en USDT, y que enlaza a la herramienta externa `trcrevokecheck.com`. La model card se presenta como una guía de consulta y revocación de aprobaciones de tokens, con secciones sobre verificación de direcciones, análisis AML y comprobación de permisos de gasto ilimitados.

El contenido es puramente informativo y de carácter comercial/marketing: incluye tablas de parámetros de escaneo (formato de dirección Base58 con prefijo T, recursos Energy/Bandwidth/TRX, puntuación AML, límites de allowance TRC-20) y preguntas frecuentes. No hay pesos, tokenizador, configuración de arquitectura ni artefactos de inferencia en la información disponible.

Su relevancia es nula desde el punto de vista de evaluación de modelos de IA: se trata de un artefacto de documentación con etiquetas que simulan metadatos de modelo (`language: ko`, `license: mit`) pero sin contenido técnico de aprendizaje automático. Se documenta aquí para dejar constancia de que no es un modelo utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es documentación de un servicio de auditoría TRC-20) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | MIT |
| Formato de pesos | no disponible (no contiene pesos) |

## Arquitectura y entrenamiento

No disponible. El repositorio no incluye ningún artefacto de modelo (archivos safetensors, GGUF, tokenizador, configuración de transformer, MoE o SSM). El README describe únicamente un procedimiento de consulta de datos públicos de la cadena TRON: verificación de formato de dirección Base58 con prefijo T de 34 caracteres, consulta de recursos Energy/Bandwidth/TRX, cribado AML con puntuación de riesgo y detección de direcciones sancionadas, revisión de allowances TRC-20 activas y comprobación de flags de multisig.

No hay información sobre datos de entrenamiento, tokens procesados, composición del dataset, RLHF, DPO ni innovaciones técnicas de inferencia. Las etiquetas del repositorio (`tron`, `trc20`, `usdt`, `address-verification`, `smart-contract-audit`, `token-approvals`) describen el dominio del servicio documentado, no capacidades de un modelo.

## Capacidades

- No es un modelo de lenguaje: no genera texto, no razona, no escribe código ni resuelve matemáticas.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües más allá del coreano en que está redactada la documentación.
- El contenido describe funcionalidades del servicio externo enlazado: consulta de allowances TRC-20, detección de aprobaciones ilimitadas, verificación de direcciones TRON, cribado AML de USDT y comprobación de flags de multisig. Estas capacidades pertenecen a la herramienta web, no al repositorio.

## Casos de uso

- Auditoría de aprobaciones TRC-20: un usuario puede seguir la guía para identificar contratos con permiso de gasto ilimitado sobre su USDT y revocarlos desde su billetera, reduciendo el riesgo de robo en caso de compromiso del contrato.
- Verificación previa a transferencias P2P u OTC: la guía propone comprobar la puntuación AML y la exposición a direcciones sancionadas antes de recibir USDT, para evitar congelaciones en exchanges.
- Comprobación de recursos de red: permite consultar Energy, Bandwidth y saldo de TRX antes de ejecutar transacciones o despliegues de contratos en TRON.
- Detección de cambios de propiedad o multisig: la sección PRE-SCAN ayuda a identificar flags de multisig o transferencias de ownership que podrían indicar pérdida de control de la cuenta.
- Formación de usuarios sobre seguridad en TRON: el documento sirve como material divulgativo sobre el riesgo de las aprobaciones ilimitadas y las buenas prácticas de revocación.
- Integración como referencia documental: desarrolladores de wallets o dashboards podrían usar la lista de comprobaciones (ADDR, AML, TRC-20, PRE-SCAN) como especificación funcional de un módulo de auditoría de direcciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable, por lo que no existen métricas de MMLU, HumanEval, GSM8K ni de ninguna otra tarea de IA.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos que cargar.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica.
- Latencia y throughput: no aplica.

El único requisito para consumir el contenido es un navegador o un lector de Markdown para consultar el README y, si se desea usar el servicio descrito, acceso a la herramienta web enlazada.

## Comparativa con modelos similares

No disponible. No existe una categoría de modelos comparable porque el artefacto no es un modelo de IA. Como referencia de la categoría de "documentación de auditoría de allowances TRC-20", el único elemento comparable sería la propia herramienta enlazada (`trcrevokecheck.com`), de la que no se dispone de especificaciones técnicas verificables en la información proporcionada.

| Aspecto | Este repositorio | Modelo de IA típico |
|---|---|---|
| Contenido | README en coreano con guía de auditoría TRC-20 | Pesos, tokenizador y configuración |
| Licencia | MIT | Variable (Apache, Llama, MIT, etc.) |
| Uso | Consulta documental | Inferencia de lenguaje |
| Evaluabilidad | Ninguna | Benchmarks estándar |

## Limitaciones y advertencias

- No es un modelo de IA: no debe registrarse ni desplegarse como tal en pipelines de inferencia.
- El repositorio actúa como página de aterrizaje promocional de un servicio externo (`trcrevokecheck.com`); conviene tratar el enlace con cautela y verificar la legitimidad del dominio antes de introducir direcciones.
- La documentación afirma que el servicio es de solo lectura y que nunca solicita frase semilla ni clave privada; aun así, cualquier herramienta de terceros que pida datos sensibles debe considerarse sospechosa.
- El contenido está únicamente en coreano, lo que limita su uso a hispanohablantes sin traducción.
- No se ofrece información verificable sobre el funcionamiento interno del servicio enlazado, su modelo de negocio ni el tratamiento de los datos consultados.
- La licencia MIT del repositorio cubre el texto del README, no implica ninguna garantía sobre el servicio externo referenciado.
- El aviso del propio documento indica que no constituye asesoramiento de inversión, legal ni regulatorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jasonturner071822/trc20-revoke-ko-revoke-6f4f49
- Servicio externo enlazado en la model card: https://trcrevokecheck.com/ko/?s=hf&c=revoke
