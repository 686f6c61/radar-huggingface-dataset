# anthonygarcia4352/tron-aml-vi-aml-17ee68

## Resumen

`anthonygarcia4352/tron-aml-vi-aml-17ee68` es un repositorio de Hugging Face publicado por el usuario `anthonygarcia4352` que, pese a su identificador de modelo, no contiene un modelo de lenguaje: la model card describe una herramienta de análisis de direcciones TRON y de evaluación de riesgo AML para tokens USDT TRC-20, con interfaz en vietnamita. El contenido se limita a una ficha técnica de especificaciones de consulta (formato de dirección, recursos de red, cribado AML, autorizaciones TRC-20) y a un enlace a un servicio web externo (`tronaddrcheck.com`) que realiza las comprobaciones.

La relevancia del repositorio es, por tanto, documental y de descubrimiento: sirve como puerta de entrada a un verificador de direcciones de solo lectura sobre el libro mayor público de TRON, orientado a revisar riesgos antes de transferencias P2P u OTC de USDT. No se proporciona información sobre arquitectura de red neuronal, parámetros, contexto, datos de entrenamiento ni benchmarks, por lo que esta ficha refleja únicamente lo que consta en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no describe un modelo de red neuronal; la model card documenta una herramienta de consulta de direcciones TRON) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | MIT |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura de modelo, proceso de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste como RLHF o DPO. La model card no describe una red neuronal ni pesos asociados; su contenido es una especificación funcional de una herramienta de análisis de direcciones TRON con las siguientes comprobaciones documentadas:

- **ADDR**: validación del formato Base58 con prefijo `T` (34 caracteres), estado de activación de la cuenta en cadena y recursos disponibles de Energy y Bandwidth.
- **AML**: evaluación de puntuación de riesgo de origen de fondos, rastros de interacción con direcciones sancionadas o flujos de USDT contaminados.
- **TRC-20**: listado de contratos inteligentes y *spenders* con autorización activa para retirar USDT u otros tokens TRC-20 sin nueva firma.
- **PRE-SCAN**: comprobación de indicadores multi-firma, cambios de clave de propietario o permisos administrativos anómalos.

La herramienta se declara de solo lectura sobre el libro mayor público y no requiere firma ni clave privada para las consultas.

## Capacidades

- Consulta de estado de activación de direcciones TRON y de sus recursos Energy, Bandwidth y TRX.
- Evaluación de riesgo AML de USDT TRC-20 mediante puntuación de riesgo y detección de fondos contaminados.
- Listado de autorizaciones (*allowances*) activas de contratos inteligentes y *spenders* sobre tokens TRC-20.
- Detección de indicadores multi-firma y permisos administrativos anómalos en la dirección analizada.
- Interfaz en vietnamita.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, al no tratarse de un modelo de lenguaje.

## Casos de uso

- **Revisión previa a transferencias P2P u OTC de USDT**: el usuario introduce una dirección TRON y obtiene un informe de riesgo AML antes de aceptar el pago, reduciendo el riesgo de recibir fondos vinculados a carteras fraudulentas, mezcladores o listas negras que podrían provocar el bloqueo de la cuenta en un exchange.
- **Auditoría de autorizaciones TRC-20**: permite identificar contratos y *spenders* con permiso de gasto ilimitado sobre el saldo de USDT y revocarlos o fijarlos a cero antes de que sean explotados.
- **Verificación de recursos de red antes de operar**: la consulta de Energy y Bandwidth ayuda a estimar el coste en TRX de una transferencia TRC-20 y a decidir si conviene alquilar Energy o mantener TRX suficiente.
- **Detección de configuración multi-firma anómala**: útil para equipos que gestionan tesorería en TRON y quieren confirmar que no se han introducido cambios de propietario o permisos administrativos no autorizados.
- **Cumplimiento en procesos de incorporación de contrapartes cripto**: un equipo de compliance puede usar el cribado AML como primer filtro documental antes de habilitar una dirección como contraparte recurrente.
- **Formación y concienciación de usuarios**: la ficha y el flujo de tres pasos (pegar dirección, revisar informe, actuar antes de transferir) sirven como material divulgativo para explicar por qué conviene revisar una dirección antes de mover USDT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al no tratarse de un modelo de lenguaje, no aplican métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- No se documentan requisitos de VRAM ni de GPU, ya que el repositorio no contiene pesos de modelo.
- El servicio descrito en la model card es una herramienta web accesible desde navegador; el autor no detalla la infraestructura de servidor ni el modelo de despliegue.
- No se indican opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI u otras) ni latencia o throughput estimados.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan establecer una comparación.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado: el identificador y las etiquetas pueden llevar a confusión si se espera un modelo de lenguaje o de clasificación.
- La model card remite a un servicio web externo (`tronaddrcheck.com`) cuya disponibilidad, exactitud y política de datos no están verificadas en la información disponible.
- La evaluación AML descrita es una puntuación de riesgo basada en datos públicos en cadena; no constituye asesoramiento financiero ni legal, tal como indica el propio autor.
- El alcance se limita a TRON y a tokens TRC-20 (en particular USDT); no cubre otras cadenas ni otros estándares de token.
- La documentación está íntegramente en vietnamita, lo que limita su uso por parte de lectores que no dominen ese idioma.
- El autor advierte explícitamente de que nunca deben introducirse frases semilla de 12 o 24 palabras ni claves privadas en la herramienta; cualquier servicio que las solicite debe considerarse sospechoso.
- La licencia MIT se aplica al contenido del repositorio; no se especifican condiciones de uso del servicio web externo enlazado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anthonygarcia4352/tron-aml-vi-aml-17ee68
- Herramienta enlazada en la model card (vietnamita): https://tronaddrcheck.com/vi/?s=hf&c=aml
