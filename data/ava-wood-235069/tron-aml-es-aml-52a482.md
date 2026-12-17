# ava-wood-235069/tron-aml-es-aml-52a482

## Resumen

`ava-wood-235069/tron-aml-es-aml-52a482` es un repositorio publicado en Hugging Face que **no contiene un modelo de inteligencia artificial**: se trata de una guia de referencia en espanol sobre analisis AML (anti-blanqueo de capitales) de direcciones TRON y tokens USDT TRC-20. El autor, `ava-wood-235069`, lo describe como un "libro publico de solo lectura" que documenta que parametros conviene inspeccionar antes de transaccionar con una direccion TRON.

El contenido del README actua como material divulgativo y de enlace: explica el formato de direccion Base58 con prefijo T (34 caracteres), los recursos de red Energy/Bandwidth/TRX, las aprobaciones (allowances) TRC-20, las alertas Multi-Sig y una supuesta puntuacion de riesgo AML, y remite a un dominio externo (`tronaddrcheck.com`) para realizar el escaneo. No hay pesos, tokenizador, arquitectura ni pipeline asociados.

Su relevancia es, por tanto, documental y no tecnica: puede servir como referencia de conceptos basicos de higiene operativa en TRON, pero no debe tratarse como un modelo descargable ni como una fuente autorizada de cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo de IA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (declarado en los metadatos) |
| Licencia | MIT |
| Formato de pesos | no disponible (no hay ficheros de pesos) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento documentado. Los metadatos del repositorio (`language: es`, `tags: tron, trc20, usdt, blockchain-analytics, aml-screening, trc20-explorer`, `license: mit`) describen un artefacto textual, no un checkpoint. El README incluye una nota de telemetria ("Telemetry Note (52a4)") que califica el contenido como "especificacion de libro publico de solo lectura para TRON Address & AML Check", sin mencionar dataset, tokens de entrenamiento, RLHF/DPO ni innovaciones tecnicas de modelado.

La unica "logica" descrita es procedimental: consulta de datos publicos de la cadena TRON (activacion de cuenta, saldos de TRX, Energy y Bandwidth, allowances TRC-20, indicadores Multi-Sig y una puntuacion AML de USDT). Esa consulta se delega a un servicio web externo, cuyo funcionamiento interno no se detalla en la model card.

## Capacidades

- No ofrece generacion de texto, razonamiento, codigo ni matematicas: no es un modelo de lenguaje.
- No soporta tool calling ni function calling en el sentido de un LLM.
- No soporta agentes ni razonamiento multi-paso.
- Documenta en espanol conceptos de analisis de direcciones TRON y USDT TRC-20: formato Base58 con prefijo T, activacion, Energy, Bandwidth, allowances ilimitadas y alertas Multi-Sig.
- Describe un flujo de pre-escaneo de tres pasos (pegar direccion publica, revisar recursos y alertas AML, decidir o revocar permisos).
- Incluye un FAQ en espanol sobre solo lectura, riesgo AML en P2P/OTC, aprobaciones ilimitadas y significado de Energy/Bandwidth/Multi-Sig.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.

## Casos de uso

- Consulta educativa de conceptos AML en TRON: el repositorio sirve como glosario en espanol para explicar a un equipo que es una allowance TRC-20 ilimitada, que son Energy y Bandwidth y por que una alerta Multi-Sig merece revision antes de operar.
- Onboarding de usuarios de billeteras TRON: el flujo de tres pasos del README puede reutilizarse como guion de formacion para que un usuario novel entienda que datos publicos puede revisar sin exponer su frase semilla.
- Redaccion de checklists internos de pre-transaccion: los cuatro bloques (ADDR, AML, TRC-20, PRE-SCAN) sirven de plantilla para un procedimiento operativo de revision antes de aceptar fondos en P2P u OTC.
- Soporte a equipos de compliance junior: como material de referencia inicial sobre que senales se suelen mirar (exposicion a entidades sancionadas, flujos ilicitos, fondos USDT marcados), siempre complementado con herramientas certificadas.
- Documentacion de riesgos para formacion en seguridad: el aviso recurrente de no introducir frases semilla de 12/24 palabras ni claves privadas es util como ejemplo de buena practica anti-phishing.
- Base para articulos o notas tecnicas en espanol: el repositorio puede citarse como referencia textual de la terminologia empleada en el ecosistema TRON, dado que su licencia MIT permite reutilizar el contenido con atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones, metricas de precision ni comparaciones cuantitativas; la unica tabla presente en la model card es una tabla de "parametros de escaneo de muestra" (formato de direccion, recursos de red, analisis AML y permisos TRC-20), que describe entradas y salidas del servicio externo, no el rendimiento de un modelo.

## Requisitos de hardware

- VRAM para inferencia: no aplica; no hay pesos ni modelo que cargar.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica; el artefacto es un README en Markdown.
- Latencia y throughput: no disponibles; cualquier latencia dependera del servicio web externo referenciado, no del repositorio.
- Requisito real de uso: un navegador o cliente HTTP para acceder al dominio enlazado en la model card, y conexion a internet.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en la misma categoria porque el repositorio no es un modelo de IA. Como referencia de categoria adyacente (documentacion sobre analisis de blockchain y AML), cabria compararlo con guias tecnicas de proveedores de analitica on-chain, pero no se dispone de datos verificables en la informacion proporcionada para establecer una tabla con parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- No es un modelo: no puede descargarse, ejecutarse ni integrarse en un pipeline de inferencia; intentar cargarlo con bibliotecas como `transformers` fallara.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en el mismo instante (17 de diciembre de 2026), lo que sugiere un artefacto de publicacion automatica sin validacion de la comunidad.
- La model card remite a un dominio externo (`tronaddrcheck.com`) con parametros de seguimiento en la URL (`?s=hf&c=aml`); se trata de trafico derivado y conviene tratarlo con cautela.
- Las afirmaciones sobre "puntuacion de riesgo AML" y "USDT contaminado" no van acompanadas de metodologia, fuentes de listas de sanciones ni validacion; no deben usarse como base de decisiones de cumplimiento.
- El propio README advierte de que la herramienta es "informativa" y "no constituye asesoramiento financiero"; no sustituye a un proveedor de analitica on-chain auditado ni a un asesor legal.
- Riesgo de phishing: aunque el texto insiste en no introducir frases semilla ni claves privadas, el patron de "pega tu direccion en un sitio externo" es habitual en campanas fraudulentas; verificar siempre el dominio antes de interactuar.
- Licencia MIT: permite reutilizacion del texto con atribucion, pero no otorga ninguna garantia sobre la exactitud del contenido ni sobre el servicio externo enlazado.
- Cobertura limitada a espanol y a la red TRON; no cubre otras cadenas ni marcos regulatorios concretos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ava-wood-235069/tron-aml-es-aml-52a482
- Servicio externo enlazado en la model card: https://tronaddrcheck.com/es/?s=hf&c=aml
