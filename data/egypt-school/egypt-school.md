# egypt-school/egypt-school

## Resumen

El repositorio `egypt-school/egypt-school` no contiene un modelo de inteligencia artificial, sino una aplicación web full-stack para la gestión de un colegio. Según la model card del autor, se trata de un sitio web escolar con portales diferenciados para padres, profesores y administradores, construido con un backend en Express y SQLite y un frontend en React con Vite. El despliegue se realiza mediante Docker, exponiendo el servicio en el puerto 3000.

El proyecto aparece publicado en Hugging Face bajo el espacio de nombres `egypt-school`, con fecha de creación y actualización el 18 de diciembre de 2026, cero descargas y cero likes. No se proporciona información sobre arquitectura de red neuronal, parámetros, contexto, licencia ni idiomas soportados, ya que el contenido no corresponde a un modelo de lenguaje o de visión.

Dado que la ficha se solicita para evaluar modelos de IA, la información disponible es insuficiente para caracterizarlo como tal. Los apartados siguientes reflejan esta ausencia de datos técnicos de modelo y documentan únicamente lo que el autor declara en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene una aplicación web, no un modelo de IA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el proyecto se distribuye como código fuente y contenedor Docker) |

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura de modelo, datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO. La model card describe exclusivamente la pila tecnológica de una aplicación web: backend con Express y SQLite, frontend con React y Vite, y empaquetado en Docker con `app_port: 3000`.

El procedimiento de ejecución local indicado por el autor es: `npm ci --legacy-peer-deps`, `npx vite build`, `NODE_ENV=production npx tsx server.ts`, y apertura de `http://localhost:3000`. No hay innovaciones técnicas de inferencia que destacar, como decodificación especulativa o atención lineal, porque no existe un componente de modelo generativo descrito.

## Capacidades

- No se describen capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se menciona soporte de tool calling ni function calling.
- No se menciona soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- La única funcionalidad descrita es la de una aplicación web escolar con portales para padres, profesores y administradores.
- No se menciona modo de pensamiento, audio ni otras capacidades especiales.

## Casos de uso

- Gestión escolar con portal para padres: la aplicación descrita permitiría a las familias consultar información académica y administrativa a través de una interfaz web servida en el puerto 3000.
- Portal para profesores: el backend Express con SQLite podría almacenar y servir datos de asignaturas, calificaciones y comunicaciones con los tutores.
- Portal de administración: el rol de administrador descrito en la model card permitiría gestionar usuarios, permisos y configuración del centro.
- Despliegue contenerizado: al declararse `sdk: docker` y `app_port: 3000`, el proyecto podría desplegarse en plataformas compatibles con Docker y Hugging Face Spaces.
- Prototipado de aplicaciones full-stack: la combinación React + Vite + Express + SQLite sirve como plantilla para proyectos web con autenticación por roles.
- Evaluación de repositorios en Hugging Face: el caso permite ilustrar cómo un repositorio etiquetado como modelo puede contener en realidad una aplicación, lo que resulta relevante para pipelines de curación de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se dispone de requisitos de VRAM porque no hay modelo de IA que inferir.
- No se especifican GPU recomendadas.
- No aplica la comprobación de si cabe en GPU de consumo.
- Opciones de despliegue: Docker (según `sdk: docker` y `app_port: 3000`); ejecución local con Node.js, `npm ci --legacy-peer-deps`, `npx vite build` y `NODE_ENV=production npx tsx server.ts`.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. No se identifican modelos de IA comparables porque el repositorio no contiene un modelo de lenguaje o de visión. Como referencia de proyectos de naturaleza distinta (aplicaciones web full-stack), podrían citarse plantillas genéricas de Express + React, pero no se dispone de datos verificables en la información proporcionada para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA, por lo que no debe evaluarse como tal en pipelines de selección de modelos.
- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido.
- No se especifican idiomas soportados por la interfaz ni por la documentación.
- El proyecto registra cero descargas y cero likes, sin evidencia de adopción ni mantenimiento.
- La model card no incluye información sobre seguridad, sesgos ni riesgos de alucinación, al no existir componente generativo descrito.
- Las fechas de creación y actualización (18 de diciembre de 2026) son las únicas referencias temporales disponibles; no hay historial de versiones.
- El aviso de la model card sobre ejecución local debe tratarse como documentación del autor y no como instrucciones verificadas por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/egypt-school/egypt-school
- Egypt - Wikipedia: https://en.wikipedia.org/wiki/Egypt
- Égypte — Wikipédia: https://fr.wikipedia.org/wiki/%C3%89gypte
- Voyage Égypte | Routard.com: https://www.routard.com/fr/guide/moyen-orient/egypte
- Égypte24: https://egypte24.com/
- Visitons l'Égypte: https://www.egypte.fr/
