# AI-KSK/ksk-video-40-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de IA, sino la documentacion escrita del episodio 40 de la serie AI-KSK, titulado "Wan 2.2 native first-last frame: two I2V models, 121 frames and eight steps". El material recoge las notas, enlaces y fotogramas fijos de una prueba realizada con modelos abiertos de generacion de video e imagen (Wan 2.2 y nodos personalizados de ComfyUI) sobre un brief fijo, documentando tanto los ajustes empleados como los puntos de fallo encontrados.

El valor del repositorio es de caracter divulgativo y reproducible: no redistribuye pesos, grafos de ComfyUI ni el video de salida, y declara explicitamente que AI-KSK no entreno los modelos subyacentes ni reclama autoria sobre ellos. Se publica bajo licencia Apache-2.0 y esta etiquetado con los idiomas ingles y chino, en linea con el caracter bilingue de la serie (walkthrough en Bilibili y YouTube).

Dado que no se trata de un modelo entrenado sino de un registro de episodio, la mayoria de los parametros tecnicos propios de una ficha de modelo (arquitectura, parametros, contexto, cuantizacion) no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; repositorio de notas de episodio sobre Wan 2.2 y ComfyUI) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. El material describe el uso de modelos de terceros (Wan 2.2, modelos I2V) junto con nodos personalizados de ComfyUI para generar video a partir de un primer y ultimo fotograma, con una configuracion de 121 fotogramas y ocho pasos de muestreo. AI-KSK no entreno estos modelos, no redistribuye sus pesos y no reclama autoria sobre ellos.

La contribucion del repositorio es el registro del flujo: que stack se uso, como se cableo el pipeline y donde dejo de funcionar. No se incluye ningun grafo ejecutable de ComfyUI; el montaje nodo a nodo se muestra en el walkthrough en video.

## Capacidades

- Documentacion de un flujo de generacion de video I2V (image-to-video) con primer y ultimo fotograma nativos sobre Wan 2.2.
- Registro de ajustes concretos: 121 fotogramas de salida y ocho pasos de inferencia.
- Documentacion de puntos de fallo y problemas conocidos del pipeline.
- Publicacion de fotogramas fijos de la ejecucion (sin incluir el video final).
- Anclas legibles por maquina en `episode.json` (video, companero en DEV.to, serie).
- Soporte documental bilingue (walkthrough en chino en Bilibili y en YouTube).
- No incluye grafo ejecutable, pesos, tool calling ni capacidades de agente.

## Casos de uso

- Reproducir el experimento de generacion de video I2V: un desarrollador puede seguir el walkthrough para reconstruir en su propia instancia de ComfyUI el pipeline de Wan 2.2 con primer y ultimo fotograma, ajustando rutas de modelos y versiones de nodos.
- Aprender a documentar fallos en pipelines de IA generativa: el repositorio sirve como plantilla de registro honesto de un episodio, con ajustes, puntos de ruptura y fotogramas, en lugar de una demo idealizada.
- Evaluar la viabilidad de configuraciones de bajo numero de pasos: las notas sobre ocho pasos y 121 fotogramas permiten a un equipo decidir si esa configuracion encaja en su presupuesto de computo antes de invertir en pruebas propias.
- Referencia para creadores de contenido tecnico: el formato (brief fijo, notas, enlaces, fotogramas) es reutilizable para series divulgativas sobre stacks abiertos de video e imagen.
- Punto de partida para auditoria de dependencias: al no redistribuir pesos ni grafos, el repositorio obliga a reconstruir el stack desde las fuentes originales, lo que facilita verificar licencias y versiones de cada componente de terceros.
- Consulta rapida de enlaces y recursos: `episode.json` y el README concentran los enlaces al walkthrough en Bilibili, YouTube y DEV.to, utiles para localizar el material audiovisual sin buscar en la serie completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio declara explicitamente que no publica ningun benchmark de tiempo de reloj, ya que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload, y una cifra sin esos parametros careceria de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del modelo Wan 2.2 concreto, la resolucion, el numero de fotogramas (121 en el episodio) y los ajustes de offload.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el autor advierte que todo lo mostrado depende del hardware y de las versiones.
- Opciones de despliegue: ComfyUI con nodos personalizados, segun el walkthrough; no se distribuye grafo ejecutable.
- Latencia y throughput estimados: no disponibles; no se publica benchmark de tiempo de reloj.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se ofrecen comparativas con otros modelos o repositorios de notas de episodio en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, arquitectura ni parametros; no debe evaluarse como tal.
- No se distribuye ningun grafo de ComfyUI, por lo que la pagina no se puede ejecutar ni comparar directamente con una instalacion local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de modelos y nodos; la deriva de versiones es la explicacion por defecto ante comportamientos distintos al reconstruir.
- El video de salida no se incrusta en el repositorio; solo se publican notas y fotogramas fijos.
- Las direcciones de video, disco y espejos se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- Los modelos y herramientas discutidos son lanzamientos de terceros bajo sus propios terminos; el repositorio no redistribuye pesos ni reclama autoria sobre ellos.
- La licencia Apache-2.0 cubre los contenidos del repositorio (notas y fotogramas), no los modelos de terceros referenciados.
- El README incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; debe considerarse contenido promocional.
- No hay datos de sesgos, alucinacion ni limitaciones de contexto o idioma porque no se trata de un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-40-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1Z9TEZKE4X/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=CgdaluSwWbg
- Companero escrito en DEV.to: https://dev.to/ai-ksk/wan-22-native-first-last-frame-two-i2v-models-121-frames-and-eight-steps-493i
- Plataforma de API 88API (enlace de afiliado declarado): https://88api.ai/sign-up?aff=usx3
