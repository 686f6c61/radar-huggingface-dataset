# jenniferjackson077434/trc20-revoke-th-aml-587dfb

## Resumen

El repositorio `jenniferjackson077434/trc20-revoke-th-aml-587dfb` no contiene un modelo de lenguaje ni un modelo de aprendizaje automatico en el sentido habitual: es una ficha de telemetria y especificacion publicada en Hugging Face que describe una herramienta de auditoria de permisos TRC-20 y evaluacion de riesgo AML sobre la red TRON. El autor es el usuario `jenniferjackson077434`, con licencia MIT y etiquetado unicamente en tailandes (`th`). No declara pipeline, no tiene descargas ni likes, y fue creado y actualizado el 17 de diciembre de 2026.

El contenido de la model card describe un flujo de solo lectura sobre el registro publico de TRON: verificacion de direcciones Base58 de 34 caracteres que empiezan por T, consulta de recursos de red (Energy, Bandwidth y TRX), puntuacion de riesgo AML para USDT TRC-20 y listado de allowances o permisos de gasto concedidos a contratos inteligentes y spenders. La herramienta propuesta permite revocar permisos ilimitados y detectar configuraciones anomalas de multi-firma.

Su relevancia practica es limitada desde el punto de vista de IA: no hay pesos, arquitectura, tokenizador ni datos de entrenamiento. Se trata de material de documentacion y marketing de un servicio web externo (`trcrevokecheck.com`), por lo que debe evaluarse como especificacion de producto y no como modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de IA; es una especificacion de telemetria y auditoria blockchain) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tailandes (`th`) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio no publica pesos) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado. El repositorio contiene una model card en tailandes e ingles que documenta una especificacion de telemetria para auditoria de allowances TRC-20 y evaluacion de riesgo AML sobre USDT en la red TRON. Los campos descritos son parametros de escaneo (formato de direccion Base58 con prefijo T, recursos de red Energy/Bandwidth/TRX, filtrado AML y listado de spenders con permisos activos), no hiperparametros de un modelo.

No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas de inferencia. Cualquier afirmacion sobre capacidades de analisis debe entenderse como descripcion funcional del servicio web enlazado, no como comportamiento verificable de un modelo publicado en el repositorio.

## Capacidades

- Verificacion de direcciones TRON: comprobacion del formato Base58 de 34 caracteres con prefijo T y del estado de activacion de la cuenta en cadena.
- Consulta de recursos de red: lectura de Energy, Bandwidth y saldo de TRX asociados a una direccion publica.
- Evaluacion de riesgo AML para USDT TRC-20: puntuacion de riesgo basada en el origen de fondos y en el historial de vinculacion con direcciones sancionadas o USDT contaminado, segun la descripcion del autor.
- Auditoria de allowances TRC-20: listado de contratos inteligentes y spenders con permisos de gasto activos, incluidos los ilimitados.
- Deteccion de configuraciones de multi-firma y cambios anomalos de propietario de cuenta.
- Flujo de solo lectura: la especificacion indica que no requiere clave privada ni frase semilla y que no firma transacciones.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Revision previa a operaciones P2P u OTC: consultar la puntuacion AML de una direccion antes de aceptar USDT TRC-20 reduce el riesgo de recibir fondos vinculados a fraude y de sufrir bloqueos en plataformas de intercambio.
- Revocacion de allowances ilimitadas: identificar contratos y spenders con permisos de gasto abiertos sobre USDT y retirar los que ya no se usan para limitar la exposicion ante contratos comprometidos.
- Auditoria de billeteras propias: comprobar el estado de activacion, los recursos de red disponibles y el historial de permisos de una direccion antes de firmar nuevas transacciones.
- Deteccion de configuraciones multi-firma anomalas: verificar si los permisos de propietario han sido modificados para exigir varias firmas o para cederse a terceros, lo que puede indicar un intento de secuestro de cuenta.
- Monitorizacion de direcciones de tesoreria: revisar periodicamente allowances y actividad AML de direcciones institucionales que operan con TRC-20 para detectar cambios no autorizados.
- Formacion y concienciacion en seguridad Web3: usar el flujo de escaneo descrito (introducir direccion publica, leer resultado, actuar antes de transferir) como guia operativa para equipos que gestionan activos en TRON.
- Integracion en procesos de onboarding de contrapartes: incorporar la consulta de riesgo AML como paso previo a la aprobacion de una direccion receptora en flujos de tesoreria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de precision, cobertura, latencia ni evaluaciones de deteccion de fraude. Tampoco se documenta una metodologia de puntuacion AML ni umbrales de riesgo verificables.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene pesos ni requiere GPU.
- GPU recomendadas: no aplica.
- Ejecucion en GPU de consumo: no aplica.
- Opciones de despliegue: no aplica (vLLM, llama.cpp, Ollama y TGI no son relevantes para este repositorio). El acceso al servicio descrito se realiza a traves del sitio web enlazado en la model card.
- Latencia y throughput: no disponibles; dependen del servicio externo y de la disponibilidad de la API de la red TRON.

## Comparativa con modelos similares

No disponible. No se identifican modelos comparables porque el repositorio no publica un modelo de IA. Como referencia de categoria, existen herramientas de auditoria de allowances y analisis AML para cadenas EVM y TRON (por ejemplo, exploradores de permisos y servicios de analitica on-chain), pero no se dispone de datos verificables en la informacion proporcionada para establecer una comparativa tecnica.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no hay pesos, tokenizador, arquitectura ni pipeline declarado; no puede desplegarse con herramientas de inferencia habituales.
- Contenido esencialmente promocional: la model card dirige a un dominio externo (`trcrevokecheck.com`) y no aporta documentacion tecnica verificable sobre el algoritmo de puntuacion AML.
- Sin metricas de validacion: no se documentan tasas de falsos positivos o negativos en la deteccion de direcciones sancionadas o USDT contaminado.
- Dependencia de fuentes externas: la exactitud de las puntuaciones AML depende de las listas de sanciones y de los datos on-chain consultados, que no se especifican.
- Idioma: la documentacion esta en tailandes, lo que limita su uso por equipos que no dominen ese idioma.
- Riesgo de seguridad: la propia model card advierte de no introducir frases semilla de 12 o 24 palabras ni claves privadas; cualquier flujo que las solicite debe considerarse sospechoso.
- Licencia MIT: permite uso comercial y modificacion, pero no implica garantia alguna sobre la fiabilidad del servicio descrito.
- No constituye asesoramiento financiero ni legal, segun indica el propio autor.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, sin historial de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jenniferjackson077434/trc20-revoke-th-aml-587dfb
- Herramienta enlazada en la model card: https://trcrevokecheck.com/th/?s=hf&c=aml
