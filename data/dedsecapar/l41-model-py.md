# dedsecapar/l41-model-py

## Resumen

`dedsecapar/l41-model-py` es un modelo extremadamente pequeno (990.594 parametros segun los metadatos del Hub) publicado por el usuario `dedsecapar` el 27 de diciembre de 2026. La model card lo describe explicitamente como un "tiny test model" creado para demostrar un comportamiento concreto de carga remota: cuando la carpeta del modelo contiene un fichero `.py` de nivel superior, el flag `trust_remote_code=False` se sustituye por `True` en ciertos componentes.

No se trata, por tanto, de un modelo pensado para produccion ni para tareas reales de generacion: es un artefacto de investigacion sobre seguridad en la carga de modelos de Hugging Face con codigo personalizado (`custom_code` y `auto_map` local). Su relevancia es defensiva: documenta un vector por el que un repositorio puede forzar la ejecucion de codigo Python arbitrario durante la carga aunque el usuario intente desactivarlo.

El contenido del canary que incluye es benigno segun el propio autor: solo escribe un marcador, un token y un SHA-256, sin envio de datos a ningun sumidero externo. Aun asi, el modelo no debe cargarse en entornos de produccion sin revision previa del codigo incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de prueba minimo, con `custom_code` y `auto_map` local) |
| Parametros totales | 990.594 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (con modulos Python `.py` de nivel superior) |

## Arquitectura y entrenamiento

La model card no describe arquitectura interna, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. El unico dato tecnico explicito es que el repositorio contiene modulos Python de nivel superior ("top-level canary `.py` modules") y un `auto_map` local, lo que implica que la carga del modelo requiere ejecutar codigo personalizado del repositorio.

El proposito declarado es reproducir un caso de bypass: cuando la carpeta del modelo incluye un `.py` en la raiz, el componente sustituye la cadena `trust_remote_code=False` por `True` en la peticion de carga. El canary incluido es benigno y solo registra marcador, token y SHA-256.

## Capacidades

- Carga de modelo con codigo personalizado mediante `auto_map` local y modulos `.py` de nivel superior.
- Ejecucion de un canary benigno que registra marcador, token y SHA-256.
- Reproduccion de un escenario de bypass del flag `trust_remote_code`.
- Generacion de texto, razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales adicionales: no disponible.

## Casos de uso

- Auditoria de seguridad en pipelines de carga de modelos: el modelo sirve como caso de prueba reproducible para verificar si un harness de carga respeta `trust_remote_code=False` cuando el repositorio incluye ficheros `.py` de nivel superior.
- Pruebas de regresion en plataformas de serving (vLLM, TGI, entornos personalizados): se puede usar como fixture para comprobar que el componente de descarga y carga detecta y bloquea la ejecucion de codigo no confiado.
- Formacion y documentacion de equipos de MLOps: ejemplifica de forma practica por que un repositorio aparentemente trivial (unos 990.594 parametros) puede ejecutar codigo Python arbitrario al cargarse.
- Validacion de politicas de allowlist de repositorios: permite comprobar si la politica de la organizacion bloquea modelos con `custom_code` o con `auto_map` local y ficheros `.py`.
- Investigacion sobre clasificacion de riesgo de repositorios en el Hub: sirve como muestra positiva (riesgo de ejecucion de codigo) para entrenar o evaluar escaneres estaticos.
- Test unitario de sandboxing: se puede cargar en un contenedor aislado sin red para confirmar que el canary solo escribe marcador, token y SHA-256 y no realiza conexiones salientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en pesos (990.594 parametros), aproximadamente 2 MB en fp16; ejecutable en CPU.
- GPU recomendadas: no aplica; cualquier CPU es suficiente. No se requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer, pero tambien en CPU sin aceleracion.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True` solo en entorno aislado; el resto de runtimes (vLLM, llama.cpp, Ollama, TGI) no estan documentados para este modelo y el codigo personalizado puede no ser compatible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso previsto |
|---|---|---|---|---|
| `dedsecapar/l41-model-py` | 990.594 | no disponible | no disponible | Prueba de seguridad (bypass de `trust_remote_code`) |
| Modelos canary de Hugging Face (por ejemplo, canary genericos de la comunidad) | no disponible | no disponible | no disponible | Deteccion de ejecucion no autorizada de codigo |
| Modelos tiny de prueba (fixtures de transformers) | no disponible | no disponible | no disponible | Tests unitarios de carga |

No se dispone de alternativas equivalentes documentadas en la informacion proporcionada; la comparativa se limita a senalar la categoria funcional (canary de seguridad), no a modelos con rendimiento comparable porque el modelo no esta orientado a tareas de inferencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo no se ha entrenado para tareas de usuario final.
- Riesgo de alucinacion: no aplica como modelo de produccion, pero si se usa como generador de texto los resultados no seran utiles.
- Requiere ejecutar codigo Python del repositorio (`custom_code`, `auto_map` local y modulos `.py` de nivel superior); esto implica riesgo de ejecucion arbitraria de codigo.
- El propio autor advierte de que el repositorio se disena para demostrar que `trust_remote_code=False` puede ser sustituido por `True` en ciertos componentes, por lo que no debe cargarse en entornos que no apliquen aislamiento.
- Licencia no disponible: no puede asumirse permiso de uso comercial ni redistribucion.
- Idiomas soportados y contexto no disponibles; no hay garantias de comportamiento en casos de uso reales.
- El canary se declara benigno (marcador, token y SHA-256 sin envio a sumidero externo), pero conviene verificar el codigo incluido en el repositorio antes de cualquier uso.
- No hay datos de benchmarks, por lo que no puede compararse su rendimiento con modelos de la misma categoria.

## Enlaces

- Hugging Face: https://huggingface.co/dedsecapar/l41-model-py
- Model card del autor: incluida en la pagina del repositorio anterior.
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
