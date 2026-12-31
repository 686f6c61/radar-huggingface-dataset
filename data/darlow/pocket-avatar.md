# darlow/pocket-avatar

## Resumen

Pocket Avatar es un conjunto de redes neuronales ligeras desarrollado por Steve Darlow (usuario de Hugging Face `darlow`) que convierte una fotografía de un rostro en un avatar animado con sincronización labial (*talking-head*), ejecutándose íntegramente en el navegador mediante WebGPU. El modelo no requiere servidor ni subida de datos: la librería descarga los pesos y realiza la inferencia en el dispositivo del usuario.

El componente principal es una red "pintora" de solo 2,1 MB entrenada desde cero para este proyecto, acompañada de una red "lectora" de nuevas fotografías (17 MB) y una red de movimiento (8,6 MB). El repositorio incluye además 38 personajes inventados (fotorrealistas, cartoon, anime, cómic, bloques de juguete) y 41 voces procedentes de proyectos de text-to-speech como nano-edge-tts y Kokoro, lo que permite generar vídeo de avatar a partir de texto o audio sin infraestructura adicional.

Su relevancia actual radica en que demuestra que una tarea de image-to-video con sincronización labial puede resolverse con decenas de megabytes en lugar de modelos de miles de millones de parámetros, habilitando casos de uso de privacidad estricta (procesamiento local) y despliegues ligeros en web. Todo el material propio se publica bajo licencia CC BY 4.0, incluido el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal compacta propietaria; inferencia via ONNX y TFLite; ejecucion WebGPU en navegador) |
| Parametros totales | No disponible (tamanos de pesos: 2,1 MB pintor, 17 MB lector de imagen, 8,6 MB movimiento; tamano total del repo 0,5 GB) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos distribuidos en formatos ONNX y TFLite; cuantizacion especifica no disponible |
| Idiomas soportados | No disponibles; el habla de las voces predefinidas funciona mejor en ingles, aunque la sincronizacion labial sigue grabaciones en cualquier idioma |
| Licencia | CC BY 4.0 (redes y personajes propios, tambien uso comercial; creditos: "Pocket Avatar by Steve Darlow, https://darlow.me"). El resto de componentes conserva su licencia original (Apache 2.0, MIT, BSD, CC BY) |
| Formato de pesos | ONNX, TFLite (y ficheros `.data` con los pesos propios) |

## Arquitectura y entrenamiento

No se detalla una arquitectura de transformer o SSM en la informacion disponible. El proyecto se compone de tres redes principales: una red generadora ("painter", 2,1 MB) entrenada desde cero que dibuja cada fotograma en tiempo real, una red lectora que extrae la representacion de una fotografia nueva (17 MB) y una red de movimiento (8,6 MB). Para el modelado facial a partir de una foto se apoya en el modelo de rostro del proyecto ampixa-talkinghead. La inferencia se despliega con ONNX y TFLite sobre WebGPU.

No hay datos publicados sobre numero de tokens, composicion del dataset, metodos de alineamiento como RLHF/DPO ni innovaciones tecnicas formales. El autor indica que la red principal se entrena especificamente para este proyecto y se distribuye con la libreria JavaScript `pocket-avatar`, que carga los pesos automaticamente.

## Capacidades

- Generacion de imagen a video (*image-to-video*) de rostros con animacion de habla en tiempo real.
- Sincronizacion labial (*lip-sync*) a partir de audio o de texto sintetizado por TTS.
- Lectura y animacion de fotografias nuevas mediante la red "reader".
- Biblioteca integrada de 38 personajes ficticios (fotorrealistas, cartoon, anime, comic, bloques de juguete) listos para usar.
- 41 voces integradas procedentes de nano-edge-tts y Kokoro para convertir texto en habla.
- Ejecucion 100% local en navegador con WebGPU sin subida de datos.
- Integracion sencilla como web component (`<pocket-avatar>`).
- No se documentan capacidades de tool calling, razonamiento multi-paso ni agentes.

## Casos de uso

- **Avatares en paginas web corporativas**: basta incrustar el web component y elegir uno de los 38 personajes inventados; al ejecutarse en WebGPU no requiere backend y facilita cumplimiento de privacidad.
- **Asistentes de accesibilidad**: lectura de texto con las 41 voces integradas y sincronizacion labial, util para personas con discapacidad auditiva que prefieren apoyo visual.
- **Prototipos de producto sin servidor**: validacion rapida de experiencias de video-avatar en navegador sin infraestructura GPU en la nube.
- **Generacion de contenido educativo**: creacion de videos explicativos a partir de un guion de texto usando las voces TTS y un personaje personalizado.
- **Animacion de retratos para usuarios**: el usuario puede subir su propia fotografia (con consentimiento) para generar un avatar personal animado localmente.
- **Demos y pruebas tecnicas de WebGPU**: caso de estudio para desarrolladores que quieren medir throughput de inferencia cómoda en el navegador con ONNX/TFLite.
- **Aplicaciones de baja latencia con privacidad estricta**: entornos donde el material audiovisual no puede salir del dispositivo (sanidad, banca, educación), gracias a que no hay subida de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivo con WebGPU y soporte de numeros en 16 bits (Chrome, Edge y Safari actuales).
- Tamaños de pesos pequeños (2,1 MB + 17 MB + 8,6 MB) permiten ejecucion en GPU integradas de portatiles modernos y en GPU discretas de gama media.
- No cabe esperar requisitos de VRAM propios de modelos LLM: el conjunto es de decenas de MB, por lo que consumer GPU y GPUs integradas compatibles deberian ser suficientes.
- Opciones de despliegue: libreria JavaScript propia sobre WebGPU; pesos en ONNX y TFLite; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- No se publican medidas de latencia o throughput; el autor afirma que el pintor dibuja "en vivo", por lo que la animacion es en tiempo real en hardware compatible.

## Comparativa con modelos similares

| Modelo | Tarea | Tamano / pesos | Ejecucion | Licencia | Notas |
|---|---|---|---|---|---|
| Pocket Avatar | Image-to-video (talking head) | Red principal 2,1 MB; repo 0,5 GB | Navegador via WebGPU | CC BY 4.0 (propio) | Foco en local/on-device |
| ampixa-talkinghead | Modelo facial usado como base | No disponible | No disponible | No disponible | Dependencia citada por el autor |
| Modelos talking-head tipicos en nube | Image-to-video | Decenas de MB a GB (no especificado) | Servidor GPU | Diversas | No hay datos comparables en esta ficha |

Solo se identifican como referencias los proyectos integrados por el autor (ampixa-talkinghead, nano-edge-tts, Kokoro); no se dispone de datos cuantitativos para una comparativa de rendimiento.

## Limitaciones y advertencias

- Requiere WebGPU con soporte de numeros en 16 bits; navegadores o dispositivos sin esa capacidad no ejecutan el modelo.
- Las sonrisas muy anchas no cierran completamente los labios.
- Las barbas largas se renderizan con algo menos de nitidez que el resto del rostro.
- Los giros fuertes de cabeza estan evitados por diseno.
- El habla de las voces predefinidas es mejor en ingles; la sincronizacion labial, en cambio, sigue grabaciones en cualquier idioma.
- Riesgo de alucinacion no aplicable en el sentido habitual (modelo generativo visual), pero si existe riesgo de artefactos en expresiones extremas.
- La licencia CC BY 4.0 permite uso comercial siempre que se de credito ("Pocket Avatar by Steve Darlow"); los componentes de terceros mantienen sus propias licencias (Apache 2.0, MIT, BSD, CC BY).
- El autor pide explicitamente usar solo fotos y voces propias o de personas que hayan dado su consentimiento, y no hacer que nadie aparezca diciendo algo que no dijo; todos los personajes incluidos son inventados.
- No se dispone de informacion sobre sesgos demograficos ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darlow/pocket-avatar
- Demo: https://darlow.me/avatar
- Codigo fuente: https://github.com/kerpopule/pocket-avatar
- Licencia del modelo: https://huggingface.co/darlow/pocket-avatar/blob/main/MODEL-LICENSE.md
- Creditos: https://huggingface.co/darlow/pocket-avatar/blob/main/CREDIT.md
- Licencias de terceros: https://huggingface.co/darlow/pocket-avatar/blob/main/THIRD_PARTY.md
