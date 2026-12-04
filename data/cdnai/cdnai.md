# cdnai/cdnai

## Resumen

CDNAI no es un modelo de lenguaje, sino una pasarela de API (API gateway) que agrega el acceso a cientos de modelos de terceros bajo una única clave. El repositorio de Hugging Face `cdnai/cdnai` funciona como pagina de presencia oficial del servicio y no contiene pesos, configuracion de arquitectura ni artefactos de inferencia. El autor declara licencia MIT para el contenido del repositorio, aunque esa licencia no se aplica a los modelos subyacentes que la pasarela expone.

La propuesta del servicio es unificar la integracion, la facturacion y la emision de facturas de multiples proveedores (Claude, GPT, Gemini, DeepSeek, Qwen, Seedance, ElevenLabs, entre otros) detras de interfaces compatibles con OpenAI, Anthropic y Gemini. Segun la model card, la oferta publica alcanza 288 modelos de 22 fabricantes, repartidos entre una version estandar y una version empresarial con facturacion en yuanes.

Es relevante para equipos que quieran evitar integrar SDK y contratos con cada proveedor por separado, o que necesiten facturas con IVA desde consola. No obstante, al tratarse de un intermediario y no de un modelo, no existen parametros, contexto ni benchmarks propios que evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es una pasarela de API) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo subyacente invocado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (del repositorio; los modelos subyacentes tienen sus propias licencias) |
| Formato de pesos | no disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

No aplica. CDNAI es una infraestructura de enrutamiento y facturacion, no un modelo entrenado. La model card describe una capa de compatibilidad de API: endpoints estilo OpenAI (Chat Completions y Responses), Anthropic (Messages) y Gemini nativo, con autenticacion mediante claves `sk-` configurables en cuanto a cuota, caducidad y modelos permitidos. Menciona ademas lineas primarias y de respaldo ("lineas principales y de respaldo") para la version empresarial.

No se publica informacion sobre latencia, throughput, tasa de errores, regiones de despliegue ni acuerdos de nivel de servicio. Tampoco se detalla que proveedor upstream sirve cada modelo ni como se gestiona el enrutamiento entre lineas.

## Capacidades

- Acceso agregado a modelos de texto, codigo, imagen, video y voz de multiples proveedores bajo una sola clave.
- Compatibilidad con SDK de OpenAI, Anthropic y Gemini mediante sustitucion de `base_url` y clave.
- Integracion con Claude Code mediante variables de entorno `ANTHROPIC_BASE_URL` y `ANTHROPIC_API_KEY`.
- Gestion de claves con limites de cuota, caducidad y restriccion por modelo.
- Facturacion por consumo (tokens de entrada y salida, precio diferenciado con cache) y por unidades para imagen, video y audio.
- Emision de facturas con IVA (especial y general electronica) desde consola en la version empresarial.
- Filtrado del catalogo por fabricante, tipo de modelo y elegibilidad de facturacion.

## Casos de uso

- Prototipado multi-modelo: un equipo puede comparar respuestas de Claude, GPT, Gemini o DeepSeek cambiando solo el nombre del modelo en la peticion, sin reescribir la capa de integracion.
- Migracion de SDK existente: proyectos que ya usan el SDK de OpenAI o Anthropic pueden apuntar a la pasarela cambiando `base_url` y clave, lo que reduce el trabajo de adopcion a una configuracion.
- Uso de Claude Code en entornos corporativos: la configuracion de `ANTHROPIC_BASE_URL` permite dirigir la herramienta a traves de la pasarela, util si la organizacion centraliza el gasto en un solo proveedor.
- Gestion centralizada de costes: equipos con varios productos pueden crear claves por proyecto con cuota y caducidad, y consolidar el gasto en una unica cuenta.
- Compras corporativas con factura: la version empresarial permite obtener factura con IVA desde consola, lo que simplifica el reembolso y la contabilidad frente a pagar directamente a proveedores extranjeros.
- Acceso a modelos de nicho: la version estandar incluye modelos menos comunes (por ejemplo, ElevenLabs para voz), lo que evita contratos separados con cada proveedor.
- Evaluacion rapida de proveedores: investigadores pueden lanzar el mismo prompt contra varios modelos del catalogo para comparar calidad antes de comprometerse con un proveedor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no ser un modelo, no procede comparar MMLU, HumanEval ni GSM8K; el rendimiento dependera del modelo subyacente elegido y de la latencia de la pasarela, dato no publicado.

## Requisitos de hardware

- No aplica: el servicio se consume via API HTTP, sin necesidad de GPU ni VRAM local.
- El cliente solo requiere conectividad de red y un SDK compatible (OpenAI, Anthropic o Gemini).
- Opciones de despliegue: llamadas directas a `https://api.cdnai.org/v1` (estandar) o `https://biz.cdnai.org/v1` (empresarial).
- Latencia y throughput: no disponibles; dependen del modelo y de la linea upstream asignada.
- No hay opcion de despliegue on-premise ni de pesos descargables segun la informacion disponible.

## Comparativa con modelos similares

La comparacion natural es con otras pasarelas de API multi-proveedor, no con modelos. No se dispone de datos verificables de competidores en la informacion proporcionada, por lo que se indica "no disponible" para una comparacion cuantitativa. Cualitativamente, la diferenciacion declarada es la facturacion con IVA en consola y la compatibilidad triple (OpenAI, Anthropic, Gemini), extremos que conviene verificar de forma independiente.

| Criterio | CDNAI | Alternativas |
|---|---|---|
| Tipo | Pasarela de API multi-proveedor | Pasarelas similares (no identificadas en la informacion) |
| Modelos disponibles | 288 (22 fabricantes), segun model card | no disponible |
| Compatibilidad de API | OpenAI, Anthropic, Gemini | no disponible |
| Licencia del repositorio | MIT | no disponible |
| Facturacion con IVA | Si (version empresarial) | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene un modelo: no hay pesos, tokenizador ni configuracion que descargar o ejecutar localmente.
- La licencia MIT declarada cubre el contenido del repositorio, no los modelos subyacentes, cuyos terminos dependen de cada proveedor.
- Dependencia de un intermediario: la disponibilidad, la latencia y el comportamiento dependen de las lineas upstream, sin SLA publicado.
- Las cuentas y saldos de la version estandar y la empresarial son independientes; un error de eleccion de sitio obliga a duplicar registro y recarga.
- Las cifras de catalogo (288 modelos, 22 fabricantes, 249 y 112 por version) corresponden a una fecha concreta y pueden cambiar; conviene consultar la pagina de modelos en tiempo real.
- No se publica informacion sobre residencia de datos, cumplimiento (RGPD, SOC 2) ni politicas de retencion de prompts, aspecto critico para produccion con datos sensibles.
- La denominacion de modelos en los ejemplos (`gpt-5.5`, `claude-sonnet-5-5`, `deepseek-v4-pro`) no se puede verificar de forma independiente con la informacion disponible.
- Riesgo de alucinacion y sesgos: heredado del modelo subyacente invocado, no del servicio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cdnai/cdnai
- Sitio oficial: https://cdnai.org
- API estandar: https://api.cdnai.org
- API empresarial: https://biz.cdnai.org
- Lista de modelos: https://cdnai.org/models/
- Documentacion: https://cdnai.org/docs/
- Inicio rapido: https://cdnai.org/docs/quickstart/
- Precios: https://cdnai.org/pricing/
- Facturacion: https://cdnai.org/invoice/
- Acerca de: https://cdnai.org/about/
- llms.txt: https://cdnai.org/llms.txt
- llms-full.txt: https://cdnai.org/llms-full.txt
