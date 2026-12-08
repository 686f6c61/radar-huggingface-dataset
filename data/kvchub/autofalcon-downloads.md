# KvcHub/AutoFalcon-Downloads

## Resumen

AutoFalcon-Downloads es el repositorio de distribución de la aplicación de escritorio AutoFalcon, un corrector ortográfico y gramatical en inglés que se ejecuta de forma local en el dispositivo del usuario. No se trata de un modelo de IA en sí, sino de un paquete de binarios instalables (macOS, Windows, Linux y extensiones de navegador) que embeben un modelo cuyo peso real reside en la página principal del proyecto, KvcHub/AutoFalcon. El autor es el usuario de Hugging Face KvcHub, y la licencia declarada es Apache 2.0.

El repositorio tiene un tamaño de 0,5 GB y fue creado y actualizado el 8 de diciembre de 2026, sin descargas ni likes registrados hasta la fecha. La propuesta de valor es la privacidad: el texto del usuario no sale del equipo, a diferencia de correctores en la nube como Grammarly. Está orientado exclusivamente al idioma inglés y a la corrección de texto, sin que la información disponible detalle arquitectura, número de parámetros ni ventana de contexto.

Dado que la model card no incluye especificaciones técnicas del modelo subyacente, esta ficha documenta lo que sí está publicado (formatos de distribución, plataformas, estado de firma de código) y marca explícitamente como no disponible todo aquello que el autor no ha hecho público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (corrector orientado a inglés; no se detalla multilingüismo) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible para el modelo; el repositorio contiene binarios de aplicación: .pkg, .exe, .deb (amd64 y arm64), .zip para extensiones de Chrome/Firefox |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo embebido en la aplicación. La model card únicamente indica que "el modelo está dentro de cada descarga", sin especificar si se trata de un transformer, un modelo compacto destilado, un clasificador de errores o un sistema basado en reglas combinado con un modelo neuronal. Tampoco se detallan datos de entrenamiento, número de tokens, composición del corpus ni si hubo ajuste fino con RLHF o DPO.

La única innovación destacable que se puede inferir del material publicado es el enfoque de despliegue: inferencia 100 % local y privada, empaquetada como aplicación de escritorio con integración a nivel de sistema operativo (en macOS requiere activar el permiso de Accesibilidad) y como extensión de navegador. No hay información sobre decodificación especulativa, atención lineal ni otras técnicas de optimización.

## Capacidades

- Corrección ortográfica y gramatical de texto en inglés, ejecutada localmente.
- Funcionamiento sin conexión y sin envío de datos a servidores externos (privacidad por diseño).
- Integración con el sistema operativo en macOS mediante permisos de Accesibilidad, lo que permite corregir texto en otras aplicaciones.
- Disponibilidad como extensión de navegador para Chrome, Edge, Brave y Firefox (esta última aún sin firmar).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el producto se describe como corrector de inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Corrección de correos y documentos confidenciales: al ejecutarse en local, permite revisar textos con información sensible (contratos, datos de clientes) sin que salgan del equipo, algo que los correctores en la nube no garantizan.
- Redacción en entornos sin conectividad: periodistas, personal de campo o usuarios en redes restringidas pueden corregir texto en inglés sin depender de Internet.
- Escritura en aplicaciones de terceros en macOS: gracias al permiso de Accesibilidad, el usuario puede corregir texto en editores, clientes de correo o chats sin cambiar de aplicación.
- Revisión de textos en el navegador: la extensión permite corregir formularios web, publicaciones en redes y correos web directamente en Chrome, Edge, Brave o Firefox.
- Cumplimiento normativo y protección de datos: organizaciones sujetas a RGPD que no pueden enviar contenido de usuarios a terceros pueden desplegar el corrector en estaciones de trabajo Linux (paquetes .deb para amd64 y arm64).
- Despliegue en flotas de escritorios corporativos: los instaladores nativos (.pkg, .exe, .deb) permiten distribuir la herramienta de forma masiva mediante gestión de software, con verificación de integridad vía SHA256SUMS.
- Evaluación de un corrector local para integración en productos: desarrolladores que quieran estudiar el enfoque de privacidad por diseño pueden inspeccionar los binarios y las notas de créditos (NOTICES.txt).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una aplicación de escritorio, lo probable es que use CPU o aceleración integrada, pero el autor no lo especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Plataformas soportadas: macOS 13 o superior en Apple Silicon; Windows 10/11 de 64 bits (beta, sin probar); Linux Ubuntu/Debian en amd64 y arm64 (beta); extensiones para Chrome, Edge, Brave y Firefox.
- Opciones de despliegue: instaladores nativos (.pkg firmado y verificado por Apple, .exe sin firma de código, .deb) y extensión de navegador cargada manualmente en modo desarrollador.
- Latencia y throughput: no disponibles.
- Verificación de integridad: el repositorio incluye un archivo SHA256SUMS para comprobar las descargas.

## Comparativa con modelos similares

| Producto | Tipo | Ejecución | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| AutoFalcon | Corrector de escritorio y extensión | Local | Inglés | Apache 2.0 | Publicado (beta en Windows/Linux) |
| Grammarly | Corrector en la nube | Servidor | Varios | Propietaria | Comercial |
| LanguageTool | Corrector y gramática | Local o servidor | Varios | LGPL/propietaria según edición | Comercial y open source |
| Harper | Corrector local para desarrolladores | Local | Inglés | Open source | Proyecto comunitario |

La comparación se limita a la categoría de producto, ya que no hay datos públicos de parámetros, contexto ni rendimiento de AutoFalcon que permitan una comparación técnica cuantitativa.

## Limitaciones y advertencias

- No hay información pública sobre sesgos del modelo subyacente; al estar orientado solo al inglés, no cubre otros idiomas.
- Riesgo de alucinación o de correcciones erróneas no evaluado: el autor no publica métricas de precisión ni tasas de falsos positivos.
- El instalador de Windows no está firmado con código, por lo que el sistema puede mostrar advertencias de seguridad; además se etiqueta como beta "no probada".
- Los paquetes de Linux (amd64 y arm64) también se marcan como beta.
- La extensión de Firefox no está firmada y no está publicada en la tienda de complementos, lo que limita su instalación sencilla.
- La licencia Apache 2.0 permite uso comercial, pero al no documentarse el modelo embebido ni sus dependencias, conviene revisar NOTICES.txt antes de redistribuir.
- El repositorio tiene cero descargas y cero likes, y fue creado recientemente; no hay evidencia de adopción ni de mantenimiento a largo plazo.
- El tamaño del repositorio (0,5 GB) corresponde a los binarios, no a pesos de modelo descargables de forma independiente.

## Enlaces

- Repositorio de descargas: https://huggingface.co/KvcHub/AutoFalcon-Downloads
- Página del modelo: https://huggingface.co/KvcHub/AutoFalcon
- Instalador macOS: https://huggingface.co/KvcHub/AutoFalcon-Downloads/resolve/main/AutoFalcon-1.0.3.pkg
- Instalador Windows: https://huggingface.co/KvcHub/AutoFalcon-Downloads/resolve/main/AutoFalcon-Setup-1.0.0.exe
- Paquete Linux amd64: https://huggingface.co/KvcHub/AutoFalcon-Downloads/resolve/main/autofalcon_1.0.0_amd64.deb
- Paquete Linux arm64: https://huggingface.co/KvcHub/AutoFalcon-Downloads/resolve/main/autofalcon_1.0.0_arm64.deb
- Extensión Chrome/Edge/Brave: https://huggingface.co/KvcHub/AutoFalcon-Downloads/resolve/main/AutoFalcon-chrome-1.0.2.zip
- Extensión Firefox: https://huggingface.co/KvcHub/AutoFalcon-Downloads/resolve/main/AutoFalcon-firefox-1.0.2.zip
