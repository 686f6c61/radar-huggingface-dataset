# makhazon/makhazon-portal-demo

## Resumen

`makhazon/makhazon-portal-demo` es un repositorio alojado en Hugging Face por el usuario `makhazon` que, segun su propia model card, no contiene un modelo de inteligencia artificial sino una copia de demostracion de un portal de gestion de cumplimiento (fulfillment) llamado Makhazon, en su fase 1. La model card describe una aplicacion web Node.js que se despliega en el plan gratuito de Render con `npm install` como build y `node server.js` como comando de arranque, e incluye credenciales de acceso de demostracion con datos de ejemplo.

El repositorio no declara pipeline, licencia, idiomas ni etiquetas de tarea, y no presenta pesos, arquitectura ni informacion de entrenamiento. Su relevancia practica para desarrolladores e investigadores es nula como modelo: se trata de un artefacto de tipo aplicacion web publicado en una plataforma orientada a modelos, sin ningun componente de IA asociado.

La ficha se redacta a partir de la informacion disponible en Hugging Face (metadatos y model card). Todos los campos tecnicos propios de un modelo de lenguaje se marcan como no disponibles porque no existen en la fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se dispone de informacion sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF, DPO, SFT). La model card describe unicamente una aplicacion web: un servidor Node.js (`node server.js`) con un paso de build `npm install`, pensado para ejecutarse en el plan gratuito de Render. La configuracion se realiza mediante variables de entorno `ADMIN_PHONE` y `ADMIN_PASSWORD` para el acceso de administrador, y `DEMO_SEED=1` para cargar datos de ejemplo.

El contenido de la model card esta redactado parcialmente en arabe ("مخزون — بوابة الفولفلمنت (نسخة تجريبية DEMO)"), lo que indica que el proyecto esta orientado a un portal de fulfillment en ese idioma, pero no aporta ningun detalle tecnico sobre un modelo de IA.

## Capacidades

- No se describe ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas o vision.
- No se menciona soporte de tool calling ni function calling.
- No se menciona soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues del modelo (la model card mezcla arabe e ingles, pero se refiere a la aplicacion, no a un modelo).
- La unica funcionalidad descrita es un portal web de demostracion con inicio de sesion de administrador y de comerciante, y datos de ejemplo.

## Casos de uso

- Evaluacion de despliegue web en Render: el repositorio sirve como ejemplo minimo de aplicacion Node.js con build `npm install` y arranque `node server.js` en el plan gratuito de la plataforma.
- Pruebas de flujo de autenticacion: permite probar un login de administrador basado en variables de entorno (`ADMIN_PHONE`, `ADMIN_PASSWORD`) y un login de comerciante de demostracion (telefono `01000000001`, contrasena `demo1234`).
- Carga de datos de ejemplo: la variable `DEMO_SEED=1` facilita la siembra de datos de muestra para validar pantallas del portal de fulfillment.
- Demostracion funcional del portal Makhazon (fase 1): util para presentar el flujo de cumplimiento a partes interesadas con datos ficticios.
- Pruebas de integracion continua: el par build/start documentado permite automatizar comprobaciones basicas de arranque del servidor.
- Referencia de configuracion por secretos: muestra el patron de mantener credenciales de administrador solo en los secretos del hosting, no en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene ningun modelo de IA evaluable.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos de modelo.
- GPU recomendadas: no aplica.
- Ejecucion en GPU de consumo: no aplica.
- Opciones de despliegue: el propio autor indica Render en plan gratuito, con build `npm install` y arranque `node server.js`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA, por lo que no existe una categoria de modelos comparables. Como referencia de artefactos de la misma naturaleza (aplicaciones web de demostracion), la comparacion carece de sentido frente a modelos de lenguaje.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA: no debe citarse como modelo en evaluaciones, rankings ni pipelines de inferencia.
- La licencia no esta declarada, por lo que no se puede asumir permiso de uso comercial ni redistribucion.
- La model card incluye credenciales de demostracion en texto plano (telefono `01000000001` y contrasena `demo1234`); son datos de ejemplo, pero conviene no reutilizarlas en entornos reales.
- El contenido de la model card esta parcialmente en arabe y no sigue el formato habitual de una model card de modelo, lo que dificulta su interpretacion automatica.
- No hay informacion sobre sesgos, alucinacion, limites de contexto ni idioma porque no existe un modelo subyacente.
- El despliegue en el plan gratuito de Render implica recursos limitados y posibles suspensiones del servicio, segun las condiciones de la plataforma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/makhazon/makhazon-portal-demo
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
