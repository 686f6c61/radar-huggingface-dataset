# marcuskeenton/flagged-model-rollout

## Resumen

`marcuskeenton/flagged-model-rollout` no es un modelo de IA generativa, sino un repositorio de documentación técnica publicado en Hugging Face que describe una metodología de despliegue de modelos en producción mediante feature flags. El autor, `marcuskeenton`, recoge en el README las notas de la implementación de un servicio de inferencia que mantiene cargadas simultáneamente dos versiones de un modelo (v1 y v2) y decide en tiempo de ejecución cuál responde cada petición según un flag configurable.

El problema que aborda es el coste operativo del rollback en producción: en su configuración anterior, revertir un modelo defectuoso exigía un nuevo despliegue de aproximadamente doce minutos, frente al cambio de flag que reduce la vuelta atrás a cerca de un segundo. La propuesta separa el despliegue de pesos (un deploy convencional) de la exposición de usuarios (un cambio de configuración), habilitando exposición gradual por porcentaje, segmentación por idioma o plan de cliente y rollback instantáneo.

El repositorio es relevante para equipos de MLOps que quieran adoptar canary releases ligeros sin infraestructura adicional. No contiene pesos, código ejecutable empaquetado ni artefactos de modelo: únicamente un `README.md` con el patrón de enrutamiento, consideraciones de memoria, estrategia de pruebas y automatización del pipeline. La licencia es MIT y no se declaran idiomas ni pipeline asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de documentación MLOps, no es un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio solo contiene `README.md`) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, por lo que no hay arquitectura de red, dataset ni proceso de entrenamiento que describir. Lo que documenta el repositorio es un patrón de arquitectura de servicio: un diccionario `MODELS` con dos instancias cargadas (`v1` y `v2`), una función `pick_model(user_id, attrs)` que consulta un SDK de feature flags con `default=False`, y un endpoint `/predict` que enruta la petición a la versión seleccionada y etiqueta las métricas con el identificador de modelo.

El autor destaca tres decisiones técnicas: el valor por defecto `False` para que una caída del servicio de flags degrade a v1; la inclusión de la versión del modelo en cada respuesta y en cada métrica para poder comparar v1 y v2 en los paneles; y el bucketing por `user_id` en lugar de por petición, para garantizar predicciones consistentes dentro de una misma sesión. Sobre memoria, señala que cargar dos modelos duplica el consumo y propone carga perezosa de v2 en la primera petición marcada, con descarga de v1 cuando v2 alcance el 100 % estable; si ambos no caben, recomienda un canary deployment separado.

## Capacidades

- Documentación de un patrón de enrutamiento de modelos en producción basado en feature flags.
- Ejemplo de código en Python con un SDK de flags genérico y un endpoint FastAPI-like (`/predict`).
- Estrategia de rollback instantáneo sin redeploy (cambio de flag en aproximadamente un segundo).
- Exposición gradual y segmentada: usuarios internos, 1 %, luego incrementos; targeting por segmento de cliente o idioma.
- Gestión de memoria para dos versiones simultáneas: carga perezosa y descarga controlada.
- Estrategia de pruebas con doble pasada: suite de evaluación contra ambas versiones y replay de peticiones de producción con el flag forzado a on y a off.
- Automatización del pipeline: versionado de pesos en el Hub, build de imagen con ambas versiones, health check post-deploy y ampliación manual del flag.
- Proceso de limpieza: eliminación de v1, del flag y de los tests de estado off tras dos semanas al 100 %.

## Casos de uso

- Despliegue gradual de un clasificador de sentimiento: el patrón descrito permite exponer v2 primero a usuarios internos, luego al 1 % del tráfico y ampliar según métricas, manteniendo v1 como fallback inmediato si la precisión cae.
- Rollback ante regresión en producción: si v2 empieza a devolver etiquetas incorrectas, basta con desactivar el flag para volver a v1 en aproximadamente un segundo, evitando los doce minutos de un redeploy.
- Pruebas A/B por segmento de cliente: el enrutamiento por `user_id` y atributos (`lang`, `plan`) permite evaluar v2 solo en un idioma o en un plan concreto antes de generalizar.
- Validación de cambios de esquema en la respuesta: el replay de peticiones grabadas con el flag forzado a on y a off detecta roturas de contrato como el caso citado en el README, donde el wrapper de v2 devolvía `score` como cadena en lugar de número.
- Integración en pipelines de CI/CD: el build de la imagen de inferencia incluye ambas versiones y ejecuta las dos pasadas de test antes de desplegar con v2 desactivado, con health check que confirma la carga de ambos modelos.
- Migración planificada de modelos pequeños: para clasificadores de texto ligeros donde dos instancias caben en memoria, el patrón evita infraestructura de canary adicional y simplifica la operación.
- Gestión del ciclo de vida de flags: el procedimiento de limpieza a las dos semanas al 100 % evita que el flag se convierta en una opción de configuración oculta y olvidada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable; los únicos datos de rendimiento operativo que menciona el README son el tiempo de rollback (aproximadamente un segundo frente a doce minutos de redeploy) y la duplicación de memoria al cargar dos versiones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo concreto que se enrute, no del repositorio.
- GPU recomendadas: no disponible por la misma razón.
- Compatibilidad con GPU de consumo: no disponible; el README solo indica que para su clasificador de texto pequeño cargar dos modelos era viable y que, si ambos no caben en memoria, conviene un canary deployment separado.
- Opciones de despliegue: el patrón es agnóstico al servidor de inferencia; el ejemplo usa un servicio HTTP con un SDK de feature flags (cualquiera sirve, según el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El único dato temporal es el cambio de flag en aproximadamente un segundo y el redeploy anterior de unos doce minutos.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se han identificado alternativas comparables en la información proporcionada. Como referencia conceptual, el patrón se sitúa entre el canary deployment clásico (más infraestructura, rollback más lento) y el despliegue azul-verde (dos entornos completos), pero no hay datos de terceros en la información disponible para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, tokenizador ni artefactos de inferencia; solo un `README.md` con notas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (21 de diciembre de 2026), por lo que no hay evidencia de uso o validación por terceros.
- El código de ejemplo es ilustrativo y depende de un SDK de flags no especificado (`flags.client`); no se incluye implementación completa ni tests ejecutables.
- La duplicación de memoria al cargar dos versiones limita el patrón a modelos que quepan simultáneamente; el propio autor advierte que, si no caben, las flags son la herramienta equivocada.
- La ampliación del flag se mantiene manual por decisión del autor; no hay automatización de la exposición progresiva.
- El enrutamiento por `user_id` requiere que las peticiones lleven un identificador estable; peticiones anónimas o sin usuario necesitarían otra clave de bucketing.
- Riesgo de flags permanentes: el README reconoce que un flag que no se elimina acaba siendo una opción de configuración olvidada, y prescribe su limpieza tras dos semanas al 100 %.
- No se declaran sesgos, riesgos de alucinación ni limitaciones de idioma porque no hay modelo subyacente; esas propiedades dependerán de las versiones concretas que se enruten.
- Licencia MIT: permite uso comercial y modificación con atribución, sin garantía.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/marcuskeenton/flagged-model-rollout
- Artículo citado sobre feature flags para rollouts de modelos: https://keploy.io/blog/community/feature-flags
- Artículo citado sobre automatización de despliegues de modelos: https://keploy.io/blog/community/deployment-automation
